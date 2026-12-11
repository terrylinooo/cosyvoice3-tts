#!/usr/bin/env python3
"""cosyvoice3-tts CLI: clone a voice and read lines with CosyVoice 3 (Fun-CosyVoice3-0.5B) on your own computer.

Subcommands
  doctor        Read-only check: hardware, disk, tools, what is installed.
  setup         Show an install plan; with --yes, install the runtime, ttsfrd and the model.
  clone         Read text in the voice of a reference recording (zero_shot / cross_lingual / instruct2).
  transcribe    Write down what a reference recording says (Whisper), to check the transcript.
  codex-rule    Print a Codex rule so the Intel GPU works inside Codex.

Only the Python standard library is used here, so it runs with any python3 >= 3.9.
The model runs inside the runtime's own virtual environment (scripts/cosyvoice_worker.py).
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import platform
import random
import re
import shutil
import subprocess
import sys
from pathlib import Path

SKILL = "cosyvoice3-tts"
SKILL_VERSION = "0.2.0"
SKILL_DIR = Path(__file__).resolve().parent.parent
OUT_DEFAULT = f"{SKILL}-output"


def _home() -> Path:
    env = os.environ.get("COSYVOICE3_HOME")
    if env:
        return Path(env).expanduser()
    legacy = Path.home() / "tts" / SKILL  # location used by v0.1
    return legacy if legacy.exists() else Path.home() / ".local/share" / SKILL


HOME = _home()
STATE = HOME / "state.json"
REPO_URL = "https://github.com/FunAudioLLM/CosyVoice.git"
HF_MODEL = "FunAudioLLM/Fun-CosyVoice3-0.5B-2512"
HF_TTSFRD = "FunAudioLLM/CosyVoice-ttsfrd"
BASE, RL = "Fun-CosyVoice3-0.5B", "Fun-CosyVoice3-0.5B-RL"
SKIP_FILES = ["flow.decoder.estimator.fp32.onnx", "speech_tokenizer_v3.batch.onnx", "llm.rl.pt"]
LANGS = ["zh", "en", "ja", "ko", "de", "es", "fr", "it", "ru"]
# Packages the model really uses. The official requirements.txt adds CUDA PyTorch, TensorRT and DeepSpeed.
PKGS = ["numpy==1.26.4", "conformer==0.3.2", "diffusers==0.29.0", "hydra-core==1.3.2", "HyperPyYAML==1.2.3",
        "inflect==7.3.1", "librosa==0.10.2", "omegaconf==2.3.0", "onnx==1.16.0", "onnxruntime==1.18.0",
        "openai-whisper==20231117", "protobuf==4.25", "pyworld==0.3.4", "soundfile==0.12.1", "transformers==4.51.3",
        "x-transformers==2.11.24", "wetext==0.0.4", "modelscope==1.20.0", "lightning==2.2.4", "matplotlib==3.7.5",
        "rich==13.7.1", "pyarrow==18.1.0", "networkx==3.1", "wget==3.2", "gdown==5.1.0", "pydantic==2.7.0",
        "huggingface_hub", "opencc-python-reimplemented"]
XPU_INDEX = "https://download.pytorch.org/whl/xpu"
# macOS uses the PyPI wheels. PyTorch's last Intel-Mac release is 2.2.2.
MAC_TORCH = {"arm64": ["torch==2.3.1", "torchaudio==2.3.1"], "x86_64": ["torch==2.2.2", "torchaudio==2.2.2"]}
WHISPER_MODEL = "large-v3"
WHISPER_REPO = "Systran/faster-whisper-large-v3"
WHISPER_PKGS = ["faster-whisper", "av<16", "opencc-python-reimplemented", "pypinyin"]
TRIM = ("silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
        "silenceremove=start_periods=1:start_threshold=-45dB,afade=t=in:d=0.03,areverse")


# ---------------------------------------------------------------- helpers
def say(msg: str = "") -> None:
    print(msg, flush=True)


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, text=True, **kw)


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return (s[:40].strip("-")) or "line"


def load_state() -> dict:
    try:
        return json.loads(STATE.read_text())
    except Exception:
        return {}


def is_mac() -> bool:
    return platform.system() == "Darwin"


def mac_torch() -> list[str]:
    return MAC_TORCH.get(platform.machine(), MAC_TORCH["arm64"])


def venv_for(device: str) -> Path:
    return HOME / (".venv-xpu" if device == "xpu" else ".venv")


def installed_devices() -> list[str]:
    st = load_state()
    devs = []
    if (HOME / ".venv/bin/python").exists():
        devs.append(st.get("venv", "cpu"))  # .venv holds cpu or cuda; v0.1 installs were cpu
    if (HOME / ".venv-xpu/bin/python").exists():
        devs.append("xpu")
    return devs


def model_path(name: str | None) -> Path | None:
    name = name or os.environ.get("COSYVOICE3_MODEL")
    if name:
        p = Path(name).expanduser() if "/" in name else HOME / "models" / name
        return p
    for n in (RL, BASE):
        if (HOME / "models" / n / "llm.pt").exists():
            return HOME / "models" / n
    return None


def ttsfrd_ready() -> bool:
    return (HOME / "repo/pretrained_models/CosyVoice-ttsfrd/resource").is_dir()


def hf_cache() -> Path:
    return Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface")).expanduser()


def whisper_ready() -> bool:
    return (hf_cache() / "hub" / ("models--" + WHISPER_REPO.replace("/", "--"))).exists()


# ---------------------------------------------------------------- doctor
def detect() -> dict:
    info: dict = {"os": platform.system(), "arch": platform.machine(), "python": platform.python_version()}
    try:
        info["ram_gb"] = round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1e9, 1)
    except Exception:
        info["ram_gb"] = None
    if info["ram_gb"] is None and info["os"] == "Darwin":
        r = run(["sysctl", "-n", "hw.memsize"], capture_output=True)
        info["ram_gb"] = round(int(r.stdout.strip()) / 1e9, 1) if r.stdout.strip().isdigit() else None
    probe = HOME if HOME.exists() else Path.home()
    info["disk_free_gb"] = round(shutil.disk_usage(probe).free / 1e9, 1)
    info["tools"] = {t: bool(shutil.which(t)) for t in ("git", "uv", "unzip", "ffmpeg")}
    gpus = []
    if shutil.which("nvidia-smi") and run(["nvidia-smi", "-L"], capture_output=True).returncode == 0:
        gpus.append("nvidia")
    if info["os"] == "Linux":
        for v in Path("/sys/class/drm").glob("card*/device/vendor"):
            if v.read_text().strip() == "0x8086" and "intel" not in gpus:
                gpus.append("intel")
    info["gpus"] = gpus
    if info["os"] == "Darwin":
        info["recommended"] = "cpu"
        info["why"] = (f"macOS ({'Apple Silicon' if info['arch'] == 'arm64' else 'Intel'}): the CPU device with the "
                       "standard macOS PyTorch build. ttsfrd ships Linux x86-64 wheels only, so macOS uses the wetext "
                       "text frontend and OpenCC for Traditional Chinese.")
    elif info["os"] != "Linux" or info["arch"] != "x86_64":
        info["recommended"] = "none"
        info["why"] = "The ttsfrd text frontend ships as Linux x86-64 wheels. Use a Linux x86-64 machine."
    elif "nvidia" in gpus:
        info["recommended"] = "cuda"
        info["why"] = "NVIDIA GPU found: the cuda device follows the official requirements."
    elif "intel" in gpus:
        info["recommended"] = "xpu"
        info["why"] = ("Intel GPU found: xpu is about 2x faster per line than CPU. It needs the Intel compute "
                       "runtime (Level Zero; Arch: intel-compute-runtime). Both cpu and xpu can be installed.")
    else:
        info["recommended"] = "cpu"
        info["why"] = "No supported GPU found: CPU works (about 34 s for an 8-second line on 6 cores)."
    return info


def installed() -> dict:
    m = model_path(None)
    return {"home": str(HOME), "repo": (HOME / "repo/.git").exists(), "devices": installed_devices(),
            "ttsfrd": ttsfrd_ready(), "models": {n: (HOME / "models" / n / "llm.pt").exists() for n in (BASE, RL)},
            "default_model": str(m) if m else None, "whisper": whisper_ready()}


def cmd_doctor(a) -> int:
    info, inst = detect(), installed()
    if a.json:
        print(json.dumps({"skill_version": SKILL_VERSION, "system": info, "installed": inst}, indent=2))
        return 0
    say(f"{SKILL} {SKILL_VERSION}")
    say(f"System     {info['os']} {info['arch']}, RAM {info['ram_gb']} GB, free disk {info['disk_free_gb']} GB")
    say(f"GPU        {', '.join(info['gpus']) or 'none detected'}")
    say("Tools      " + ", ".join(f"{k} {'yes' if v else 'MISSING'}" for k, v in info["tools"].items()))
    say(f"Home       {HOME}")
    say(f"Runtime    {', '.join(inst['devices']) or 'not installed'}")
    say(f"ttsfrd     {'installed' if inst['ttsfrd'] else 'not installed (Traditional Chinese and CMU phonemes need it)'}")
    have = [n for n, ok in inst["models"].items() if ok]
    say(f"Models     {', '.join(have) or 'not downloaded'}" + (f"  (default: {Path(inst['default_model']).name})" if have else ""))
    say(f"Whisper    {'ready (--verify, transcribe)' if inst['whisper'] else 'not downloaded (only needed for --verify and transcribe)'}")
    say(f"Suggested  {info['recommended']}: {info['why']}")
    if not (inst["devices"] and have):
        say("Next       run setup (it shows the plan first and changes nothing without --yes).")
    return 0


# ---------------------------------------------------------------- setup
def plan(device: str, rl: bool, frd: bool, whisper: bool) -> dict:
    v = venv_for(device)
    p = {"device": device, "home": str(HOME), "steps": [], "downloads": [], "notes": []}
    if not (HOME / "repo/.git").exists():
        p["steps"].append(f"git clone --recursive {REPO_URL} -> {HOME / 'repo'} (Matcha-TTS is a submodule)")
    if (v / "bin/python").exists():
        p["steps"].append(f"update Python packages in {v}")
    else:
        p["steps"].append(f"create {v} (Python 3.10" + (")" if is_mac() else "; the ttsfrd wheels are cp310)"))
    if device == "cpu" and is_mac():
        p["steps"].append(f"install {', '.join(mac_torch())} from PyPI (macOS build) and the packages the model uses")
        p["notes"].append("macOS: install Xcode Command Line Tools (xcode-select --install; git and the compiler for "
                          "pyworld) and the tools with Homebrew: brew install uv ffmpeg")
    elif device == "cpu":
        p["steps"].append("install torch==2.3.1+cpu, torchaudio==2.3.1+cpu and the packages the model uses")
    elif device == "xpu":
        p["steps"].append("install PyTorch for Intel GPU (XPU), pin it in xpu-constraints.txt, install the packages, "
                          "reinstall triton-xpu, check that torch.xpu.is_available()")
        p["notes"].append("The Intel GPU needs the compute runtime (Level Zero). Arch: sudo pacman -S intel-compute-runtime")
        p["notes"].append("PyTorch XPU packages take several GB.")
    else:
        p["steps"].append("install the official requirements.txt (CUDA PyTorch)")
    if frd and not ttsfrd_ready():
        p["downloads"].append({"what": f"{HF_TTSFRD} (official text frontend: numbers, abbreviations, Traditional to Simplified)",
                               "size": "resource.zip + 2 wheels", "to": str(HOME / "repo/pretrained_models")})
    if not (HOME / "models" / BASE / "llm.pt").exists():
        p["downloads"].append({"what": f"{HF_MODEL} without the TensorRT, batch and RL files", "size": "5.1 GB",
                               "to": str(HOME / "models" / BASE)})
    if rl and not (HOME / "models" / BASE / "llm.rl.pt").exists():
        p["downloads"].append({"what": f"{HF_MODEL} llm.rl.pt (reinforcement-learning weights, default when present)",
                               "size": "about 2 GB", "to": str(HOME / "models" / RL)})
    if whisper and not whisper_ready():
        p["downloads"].append({"what": f"Whisper {WHISPER_MODEL} for --verify and transcribe", "size": "about 3 GB",
                               "to": str(hf_cache())})
    if is_mac():
        p["notes"].append("ttsfrd ships Linux x86-64 wheels only: on macOS the wetext frontend normalizes text, "
                          "OpenCC converts Traditional Chinese, and --lexicon is off (CMU phonemes need ttsfrd).")
    elif not frd:
        p["notes"].append("Without ttsfrd, Traditional Chinese is converted by OpenCC only and CMU phonemes inside Chinese lines garble the line.")
    p["writes"] = [str(HOME), str(hf_cache())]
    return p


def print_plan(p: dict) -> None:
    say(f"Setup plan  device={p['device']}")
    say("Will write to:")
    for w in p["writes"]:
        say(f"  {w}")
    say("Steps:")
    for s in p["steps"]:
        say(f"  - {s}")
    say("Downloads:" if p["downloads"] else "Downloads: none")
    for d in p["downloads"]:
        say(f"  - {d['what']} ({d['size']}) -> {d['to']}")
    for n in p["notes"]:
        say(f"Note: {n}")


def uvpip(v: Path, *args: str) -> None:
    run(["uv", "pip", "install", "-p", str(v / "bin/python"), *args], check=True)


def setup_env(device: str) -> Path:
    v = venv_for(device)
    py = v / "bin/python"
    if not py.exists():
        run(["uv", "venv", "--python", "3.10", str(v)], check=True)
    # openai-whisper's installer needs pkg_resources (removed in setuptools 81): install setuptools<81 first
    # and build it without isolation. lightning and rich are needed to load the model config.
    uvpip(v, "setuptools<81", "wheel")
    if device == "xpu":
        uvpip(v, "--index-url", XPU_INDEX, "torch", "torchaudio")
        r = run([str(py), "-c", "import torch,torchaudio;print(torch.__version__,torchaudio.__version__)"],
                capture_output=True, check=True)
        tv, tav = r.stdout.split()
        cons = HOME / "xpu-constraints.txt"  # keeps the XPU torch from being replaced by a generic build
        cons.write_text(f"torch=={tv}\ntorchaudio=={tav}\n")
        uvpip(v, "-c", str(cons), "--index-strategy", "unsafe-best-match", "--extra-index-url", XPU_INDEX,
              "--no-build-isolation-package", "openai-whisper", *PKGS)
        # openai-whisper pulls an old triton that shadows triton-xpu ("cannot import name 'make_tensordesc_args'")
        run(["uv", "pip", "uninstall", "-p", str(py), "triton"], capture_output=True)
        uvpip(v, "--reinstall-package", "triton-xpu", "--index-url", XPU_INDEX, "triton-xpu")
        r = run([str(py), "-c", "import torch; assert torch.xpu.is_available(); print(torch.xpu.get_device_name(0))"],
                capture_output=True)
        if r.returncode != 0:
            raise SystemExit("PyTorch cannot see the Intel GPU. Install the Intel compute runtime (Level Zero; "
                             "Arch: intel-compute-runtime) and run setup again, or use --device cpu.")
        say(f"XPU: {r.stdout.strip()}")
    elif device == "cpu" and is_mac():
        uvpip(v, "--no-build-isolation-package", "openai-whisper", *mac_torch(), *PKGS)
    elif device == "cpu":
        uvpip(v, "--no-build-isolation-package", "openai-whisper", "--index-strategy", "unsafe-best-match",
              "--extra-index-url", "https://download.pytorch.org/whl/cpu", "torch==2.3.1+cpu", "torchaudio==2.3.1+cpu", *PKGS)
    else:
        uvpip(v, "--no-build-isolation-package", "openai-whisper", "-r", str(HOME / "repo/requirements.txt"),
              "opencc-python-reimplemented", "huggingface_hub")
    return py


def cmd_setup(a) -> int:
    info = detect()
    device = info["recommended"] if a.device == "auto" else a.device
    if device == "none":
        raise SystemExit(info["why"])
    if is_mac() and device != "cpu":
        raise SystemExit("On macOS use --device cpu (xpu and cuda need Linux).")
    if is_mac():
        a.no_ttsfrd = True  # Linux x86-64 wheels only
    p = plan(device, not a.no_rl, not a.no_ttsfrd, a.whisper)
    if a.json and not a.yes:
        print(json.dumps(p, indent=2))
        return 0
    print_plan(p)
    if not a.yes:
        say("\nNothing was changed. Re-run with --yes to install.")
        return 0
    miss = [t for t in ("git", "uv", "unzip", "ffmpeg") if not shutil.which(t)]
    if miss:
        raise SystemExit(f"missing tools: {', '.join(miss)}")
    (HOME / "models").mkdir(parents=True, exist_ok=True)
    repo = HOME / "repo"
    if not (repo / ".git").exists():
        run(["git", "clone", "--recursive", REPO_URL, str(repo)], check=True)
    run(["git", "-C", str(repo), "submodule", "update", "--init", "--recursive"], check=True)
    py = setup_env(device)
    if not a.no_ttsfrd:
        d = repo / "pretrained_models/CosyVoice-ttsfrd"
        if not (d / "resource").is_dir():
            run([str(py), "-c", f"from huggingface_hub import snapshot_download; snapshot_download('{HF_TTSFRD}', local_dir='{d}')"], check=True)
            run(["unzip", "-q", "-o", "resource.zip", "-d", "."], cwd=d, check=True)
        wheels = sorted(str(w) for w in d.glob("ttsfrd*.whl"))
        uvpip(venv_for(device), *wheels)
    base = HOME / "models" / BASE
    if not (base / "llm.pt").exists():
        run([str(py), "-c", "from huggingface_hub import snapshot_download; "
             f"snapshot_download('{HF_MODEL}', local_dir='{base}', ignore_patterns={SKIP_FILES!r})"], check=True)
    if not a.no_rl:
        if not (base / "llm.rl.pt").exists():
            run([str(py), "-c", "from huggingface_hub import hf_hub_download; "
                 f"hf_hub_download('{HF_MODEL}', 'llm.rl.pt', local_dir='{base}')"], check=True)
        # The code has no switch for the RL weights: a second folder links every file, with llm.pt -> llm.rl.pt
        rl = HOME / "models" / RL
        rl.mkdir(exist_ok=True)
        for f in base.iterdir():
            if f.name in ("llm.pt", "llm.rl.pt"):
                continue
            link = rl / f.name
            if link.is_symlink() or link.exists():
                link.unlink()
            link.symlink_to(Path("..") / BASE / f.name)
        link = rl / "llm.pt"
        if link.is_symlink() or link.exists():
            link.unlink()
        link.symlink_to(Path("..") / BASE / "llm.rl.pt")
    if a.whisper and not whisper_ready():
        prefetch_whisper()
    st = load_state()
    if device != "xpu":
        st["venv"] = device
    st.update(skill_version=SKILL_VERSION, installed_at=dt.datetime.now().isoformat(timespec="seconds"))
    STATE.write_text(json.dumps(st, indent=2))
    say(f"\nReady. device={device}, model={model_path(None)}")
    return 0


# ---------------------------------------------------------------- whisper (verify / transcribe)
def prefetch_whisper() -> None:
    say(f"Downloading Whisper {WHISPER_MODEL} ...")
    cmd = ["uv", "run", "--no-project", "--python", "3.12"] + sum([["--with", p] for p in WHISPER_PKGS], []) + \
          ["python", "-c", f"from faster_whisper import WhisperModel; WhisperModel('{WHISPER_MODEL}', device='cpu', compute_type='int8')"]
    if run(cmd).returncode != 0:
        raise SystemExit("Whisper download failed")


def whisper(items: list[dict], mode: str, aliases: str | None = None) -> list[dict]:
    if not whisper_ready():
        raise SystemExit("Whisper is not downloaded. Run: setup --whisper (plan), then setup --whisper --yes")
    cmd = ["uv", "run", "--offline", "--no-project", "--python", "3.12"] + sum([["--with", p] for p in WHISPER_PKGS], []) + \
          ["python", "-I", str(SKILL_DIR / "scripts" / "verify.py")]
    payload = {"mode": mode, "model": WHISPER_MODEL, "aliases": aliases, "items": items}
    r = run(cmd, input=json.dumps(payload), capture_output=True, env={**os.environ, "HF_HUB_OFFLINE": "1"})
    out = []
    for line in r.stdout.splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            pass
    if r.returncode != 0 and not out:
        raise SystemExit("Whisper failed:\n" + r.stderr[-1500:])
    return out


def cmd_transcribe(a) -> int:
    for r in whisper([{"file": str(Path(a.ref).resolve()), "text": "", "lang": a.lang}], "transcribe"):
        say(r.get("heard", ""))
    say("\nCheck this against the recording word for word before using it as --ref-text.")
    return 0


# ---------------------------------------------------------------- generate
def load_jobs(a) -> list[dict]:
    if a.jobs:
        jobs = json.loads(Path(a.jobs).read_text(encoding="utf-8"))
        for i, j in enumerate(jobs, 1):
            j.setdefault("id", f"line-{i:02d}")
        return jobs
    if a.text_file:
        lines = [l.strip() for l in Path(a.text_file).read_text(encoding="utf-8").splitlines() if l.strip()]
    elif a.text:
        lines = [a.text.strip()]
    else:
        raise SystemExit("Text is required (--text, --text-file or --jobs)")
    base = slugify(a.name or "line")
    return [{"id": base if len(lines) == 1 else f"{base}-{i:02d}", "text": t} for i, t in enumerate(lines, 1)]


def load_lexicon(path: str | None) -> list[list[str]]:
    lex = []
    if path:
        for line in Path(path).read_text(encoding="utf-8").splitlines():
            f = line.split("\t")
            if len(f) >= 2 and f[0].strip() and not line.startswith("#"):
                lex.append([f[0].strip(), f[1].strip()])
    return lex


def postprocess(raw: Path, outdir: Path, stem: str, sr: int, formats: list[str]) -> dict:
    files = {"raw_wav": str(raw.relative_to(outdir))}
    if not shutil.which("ffmpeg"):
        return files
    wav = outdir / f"{stem}.wav"
    # loudnorm resamples to 192 kHz internally, so set the output rate back to the model's rate
    af = TRIM + ",loudnorm=I=-16:TP=-1.5:LRA=11"
    if run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(raw), "-af", af, "-ar", str(sr), str(wav)],
           capture_output=True).returncode != 0:
        return files
    files["wav"] = wav.name
    for fmt in formats:
        codec = ["-c:a", "libmp3lame", "-b:a", "160k"] if fmt == "mp3" else ["-c:a", "libvorbis", "-q:a", "6"]
        out = outdir / f"{stem}.{fmt}"
        if run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), *codec, str(out)], capture_output=True).returncode == 0:
            files[fmt] = out.name
    return files


def preview_page(outdir: Path, m: dict) -> None:
    rows = []
    for it in m["items"]:
        if not it["ok"]:
            continue
        src = it["files"].get("mp3") or it["files"].get("wav") or it["files"]["raw_wav"]
        v = it.get("verify")
        vtxt = "" if not v else (" · Whisper OK" if v.get("ok") else f" · Whisper heard: {html.escape(v.get('heard', ''))}")
        extra = " · ".join(x for x in (it.get("mode"), it.get("instruct")) if x)
        rows.append(f"<tr><td>{html.escape(it['id'])}<br><small>seed {it['seed']} · {html.escape(extra)}{vtxt}</small></td>"
                    f"<td>{html.escape(it['text'])}</td><td><audio controls preload=none src=\"{html.escape(src)}\"></audio></td></tr>")
    page = (f"<!doctype html><meta charset=utf-8><title>{html.escape(m['name'])}</title>"
            "<style>body{font:15px system-ui;max-width:1000px;margin:2em auto;padding:0 1em}td{padding:6px 10px;vertical-align:top}"
            "tr:nth-child(even){background:#f6f6f6}</style>"
            f"<h1>{html.escape(m['name'])}</h1><p>CosyVoice 3 ({html.escape(Path(m['model']).name)}) · {html.escape(m['device'])}"
            f" · cloned from {html.escape(Path(m['reference']['audio']).name)}</p><table>{''.join(rows)}</table>"
            "<p><small>Generated locally with Fun-CosyVoice3-0.5B (Apache-2.0). Sharing this page also shares the text.</small></p>")
    (outdir / "index.html").write_text(page, encoding="utf-8")


def pick_mode(lang: str, instruct: str | None, ref_text: str | None) -> str:
    if instruct:
        return "instruct2"
    return "zero_shot" if lang in ("zh", "yue") and ref_text else "cross_lingual"


def cmd_clone(a) -> int:
    jobs = load_jobs(a)
    if not 1 <= a.n <= 10:
        raise SystemExit("--n must be between 1 and 10")
    if not Path(a.ref).is_file():
        raise SystemExit(f"Reference recording not found: {a.ref}")
    ref_text = (Path(a.ref_text_file).read_text(encoding="utf-8").strip() if a.ref_text_file else (a.ref_text or "").strip()) or None
    lexicon = load_lexicon(a.lexicon)
    if lexicon and is_mac():
        raise SystemExit("--lexicon needs ttsfrd, which ships Linux x86-64 wheels only. Leave it out on macOS.")
    seeds = [a.seed + i for i in range(a.n)] if a.seed is not None else random.sample(range(1, 2**31 - 1), a.n)
    devs = installed_devices()
    device = a.device
    if device == "auto":
        # Moving the model to the Intel GPU takes about 52 s; for one or two takes the CPU finishes first.
        device = "xpu" if "xpu" in devs and (len(jobs) * a.n >= 3 or not [d for d in devs if d != "xpu"]) else \
                 next((d for d in devs if d != "xpu"), "cpu")
    model = model_path(a.model)
    name = slugify(a.name or jobs[0]["text"])

    tasks = []
    for j in jobs:
        lang = j.get("lang") or a.lang
        inst = j.get("instruct", a.instruct)
        for s in seeds:
            tasks.append({"id": j["id"], "text": j["text"], "lang": lang, "instruct": inst,
                          "speed": j.get("speed", a.speed), "raw": bool(j.get("raw")), "seed": s,
                          "mode": pick_mode(lang, inst, ref_text)})

    if a.dry_run:
        say(f"Dry run: {len(jobs)} line(s) x {a.n} take(s) = {len(tasks)}, seeds {seeds}, device {device}")
        say(f"runtime:   {venv_for(device) / 'bin/python'}" + ("" if device in devs else "  NOT INSTALLED (run setup)"))
        say(f"model:     {model if model and (model / 'llm.pt').exists() else 'NOT DOWNLOADED (run setup)'}")
        say(f"reference: {Path(a.ref).resolve()}  transcript: {ref_text or '(none: cross_lingual, timbre only)'}")
        if lexicon:
            say(f"lexicon:   {len(lexicon)} word(s) replaced by CMU phonemes in Chinese lines")
        for t in tasks:
            say(f"  {t['id']} seed {t['seed']}: {t['mode']} lang={t['lang']} speed={t['speed']}"
                + (f" instruct={t['instruct']!r}" if t["instruct"] else "") + f"  | {t['text']}")
        say(f"Output would go to ./{a.out_dir or OUT_DEFAULT}/<time>-{name}/")
        return 0

    if device not in devs:
        raise SystemExit(f"The {device} runtime is not installed. Run: setup --device {device}")
    if not model or not (model / "llm.pt").exists():
        raise SystemExit("The CosyVoice 3 model is not downloaded. Run: setup")
    if a.verify and not whisper_ready():
        raise SystemExit("--verify needs Whisper. Run: setup --whisper (plan), then with --yes")

    outdir = Path(a.out_dir or OUT_DEFAULT).resolve() / f"{dt.datetime.now():%Y%m%d-%H%M%S}-{name}"
    while outdir.exists():
        outdir = outdir.with_name(outdir.name + "-x")
    (outdir / "raw").mkdir(parents=True)
    for t in tasks:
        t["out"] = str(outdir / "raw" / f"{t['id']}-seed{t['seed']}.wav")
    payload = {"home": str(HOME), "model_dir": str(model), "device": device, "ref": str(Path(a.ref).resolve()),
               "ref_text": ref_text, "lexicon": lexicon,
               "jobs": [{k: t[k] for k in ("text", "lang", "instruct", "speed", "raw", "seed", "out")} for t in tasks]}
    say(f"Generating {len(tasks)} take(s) with {model.name} on {device} ...")
    py = venv_for(device) / "bin/python"
    p = subprocess.Popen([str(py), str(SKILL_DIR / "scripts" / "cosyvoice_worker.py")], text=True,
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                         env={**os.environ, "HF_HUB_OFFLINE": "1"})
    p.stdin.write(json.dumps(payload))
    p.stdin.close()
    done, load = {}, {}
    for line in p.stdout:
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("event") == "loaded":
            load = ev
            say(f"  model loaded ({ev['secs']} s, text frontend: {ev['frontend']})")
            if ev["frontend"] != "ttsfrd":
                say("  note: ttsfrd is not installed; Traditional Chinese is converted by OpenCC only")
        elif ev.get("event") == "done":
            done[ev["job"]["out"]] = ev["job"]
            say(f"  {Path(ev['job']['out']).stem}: done ({ev['job']['secs']} s, {ev['job']['mode']})")
    err = p.stderr.read()
    p.wait()
    gpu_hidden = device == "xpu" and ("No XPU devices" in err or "_xpu_init" in err or "PI_ERROR" in err)
    if gpu_hidden:
        say("  GPU_NOT_VISIBLE: PyTorch cannot see the Intel GPU. If an agent sandbox runs this command, run it outside\n"
            "  the sandbox, or use --device cpu. Codex users can allow it permanently: see `codex-rule`.")

    items = []
    for t in tasks:
        r = done.get(t["out"])
        it = {k: t[k] for k in ("id", "text", "lang", "instruct", "speed", "seed", "mode")}
        it["ok"] = bool(r)
        if r:
            it.update(gen_secs=r["secs"], audio_secs=r["audio_secs"], model_text=r["model_text"])
            it["files"] = postprocess(Path(t["out"]), outdir, f"{t['id']}-seed{t['seed']}", r["sample_rate"], a.formats)
        else:
            it["error"] = ("GPU_NOT_VISIBLE: " if gpu_hidden else "") + err[-800:]
        items.append(it)

    if a.verify:
        ok_items = [i for i in items if i["ok"]]
        res = whisper([{"file": str(outdir / (i["files"].get("wav") or i["files"]["raw_wav"])), "text": i["text"],
                        "lang": i["lang"]} for i in ok_items], "check", aliases=a.lexicon)
        for i, r in zip(ok_items, res):
            i["verify"] = r

    manifest = {"skill": SKILL, "skill_version": SKILL_VERSION, "created": dt.datetime.now().isoformat(timespec="seconds"),
                "name": name, "mode": "clone", "model": str(model), "device": device, "request": a.request or "",
                "reference": {"audio": str(Path(a.ref).resolve()), "transcript": ref_text},
                "lexicon": a.lexicon, "seeds": seeds, "load_secs": load.get("secs"), "text_frontend": load.get("frontend"),
                "post": {"enabled": bool(shutil.which("ffmpeg")), "trim": True, "fade_out_ms": 30, "loudness_lufs": -16,
                         "formats": ["wav", *a.formats]},
                "items": items}
    (outdir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    ok = [i for i in items if i["ok"]]
    if ok:
        preview_page(outdir, manifest)
    say(f"\n{len(ok)}/{len(items)} done -> {outdir}")
    for i in ok:
        v = i.get("verify")
        tag = "" if not v else ("  [Whisper OK]" if v.get("ok") else f"  [Whisper heard: {v.get('heard', '')}]")
        say(f"  {i['id']} seed {i['seed']}: " + ", ".join(x for k, x in i["files"].items() if k != "raw_wav") + tag)
    if ok:
        say(f"  preview: {outdir / 'index.html'}")
    if not ok and err:
        say(err[-1500:])
    if not shutil.which("ffmpeg"):
        say("  (ffmpeg not found: kept the raw WAV files only)")
    return 0 if len(ok) == len(items) else 1


# ---------------------------------------------------------------- codex rule
def cmd_codex_rule(a) -> int:
    script = Path(__file__)
    paths = sorted({str(script.resolve()), str(script.absolute())})
    say(f"# Save as ~/.codex/rules/{SKILL}.rules, then restart Codex.")
    say("# Lets Codex run this script outside its sandbox without asking, so it can use the Intel GPU.")
    for pth in paths:
        say("prefix_rule(")
        say(f'    pattern = ["python3", "{pth}"],')
        say('    decision = "allow",')
        say('    justification = "CosyVoice 3 runs on the Intel GPU, which the Codex sandbox hides",')
        say(")")
    return 0


# ---------------------------------------------------------------- main
def formats_arg(v: str) -> list[str]:
    return [x for x in v.split(",") if x in ("mp3", "ogg")]


def main() -> int:
    ap = argparse.ArgumentParser(prog="cosyvoice3_tts.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("doctor", help="read-only system check")
    d.add_argument("--json", action="store_true")

    s = sub.add_parser("setup", help="show install plan; --yes to install")
    s.add_argument("--device", choices=["auto", "cpu", "xpu", "cuda"], default="auto")
    s.add_argument("--no-rl", action="store_true", help="skip the RL weights (llm.rl.pt, about 2 GB)")
    s.add_argument("--no-ttsfrd", action="store_true", help="skip the official text frontend (not recommended)")
    s.add_argument("--whisper", action="store_true", help="also download Whisper for --verify and transcribe")
    s.add_argument("--yes", action="store_true", help="actually install")
    s.add_argument("--json", action="store_true")

    t = sub.add_parser("transcribe", help="Whisper transcript of a reference recording")
    t.add_argument("ref")
    t.add_argument("--lang", help="language code (zh, en, ja ...); default: detect")

    sub.add_parser("codex-rule", help="print a Codex rule so the Intel GPU works inside Codex")

    g = sub.add_parser("clone", help="read text in the voice of a reference recording")
    g.add_argument("--text", help="the line to read")
    g.add_argument("--text-file", help="file with one line per row")
    g.add_argument("--jobs", help='JSON file: [{"id", "text", "lang", "instruct", "speed", "raw"}]; only text is required')
    g.add_argument("--ref", required=True, help="reference recording (wav, 5-10 s, one speaker, clean)")
    g.add_argument("--ref-text", help="exact transcript of the reference (Chinese lines: zero_shot, closest match)")
    g.add_argument("--ref-text-file", help="file containing the transcript")
    g.add_argument("--lang", default="zh", choices=LANGS + ["yue"], help="language of the text (dialects use zh)")
    g.add_argument("--instruct", help="instruction in Simplified Chinese or English, e.g. 请用广东话表达。")
    g.add_argument("--speed", type=float, default=1.0, help="speaking rate multiplier")
    g.add_argument("--lexicon", help="TSV: word<TAB>CMU phonemes<TAB>Whisper spellings (Chinese lines only)")
    g.add_argument("--model", help=f"model folder name or path (default {RL} when present, else {BASE})")
    g.add_argument("--device", choices=["auto", "cpu", "xpu", "cuda"], default="auto")
    g.add_argument("--name", help="short name for files and the output folder")
    g.add_argument("--request", help="the user's original wording, saved in the manifest")
    g.add_argument("--n", type=int, default=1, help="takes per line (1-10)")
    g.add_argument("--seed", type=int, help="first seed; others count up from it (default: random)")
    g.add_argument("--out-dir", help=f"parent folder (default ./{OUT_DEFAULT})")
    g.add_argument("--formats", type=formats_arg, default=["mp3"], help="extra formats besides WAV: mp3, ogg")
    g.add_argument("--verify", action="store_true", help="transcribe each take with Whisper and compare")
    g.add_argument("--dry-run", action="store_true", help="print what would be generated, write nothing")

    a = ap.parse_args()
    return {"doctor": cmd_doctor, "setup": cmd_setup, "transcribe": cmd_transcribe,
            "codex-rule": cmd_codex_rule, "clone": cmd_clone}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
