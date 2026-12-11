"""Runs inside the CosyVoice 3 virtual environment. Loads the model once, then generates every job.

stdin : {"home": "...", "model_dir": "...", "device": "cpu|xpu|cuda", "ref": "/abs/ref.wav", "ref_text": "..." | null,
         "lexicon": [["Claude", "[K][L][AO1][D]"], ...],
         "jobs": [{"text": "...", "lang": "zh", "instruct": null, "speed": 1.0, "raw": false, "seed": 1, "out": "/abs.wav"}]}
stdout: one JSON event per line: {"event": "loaded", "secs", "frontend"} / {"event": "done", "job": {...}}
"""
import json
import re
import sys
import time
import warnings

warnings.filterwarnings("ignore")

SYS = "You are a helpful assistant."
ZH = ("zh", "yue")


def main():
    req = json.load(sys.stdin)
    home = req["home"]
    sys.path[:0] = [f"{home}/repo", f"{home}/repo/third_party/Matcha-TTS"]
    import soundfile as sf
    import torch
    from opencc import OpenCC
    from cosyvoice.cli.cosyvoice import AutoModel
    from cosyvoice.utils.common import set_all_random_seed

    # ttsfrd converts Traditional to Simplified by itself; OpenCC covers installs without it.
    t2s = OpenCC("t2s").convert
    t0 = time.time()
    m = AutoModel(model_dir=req["model_dir"])
    if req["device"] == "xpu":
        # The official code only knows CUDA. Load on CPU, then move the three networks to the Intel GPU.
        dev = torch.device("xpu")
        for n in ("llm", "flow", "hift"):
            getattr(m.model, n).to(dev)
        m.model.device = dev
        m.frontend.device = dev
    frontend = "ttsfrd" if getattr(m.frontend, "use_ttsfrd", False) else "none"
    print(json.dumps({"event": "loaded", "secs": round(time.time() - t0, 1), "frontend": frontend}), flush=True)

    ref, ref_text = req["ref"], req.get("ref_text")
    for job in req["jobs"]:
        lang = job.get("lang") or "zh"
        text = job["text"].replace("\n", " ").strip()
        if lang in ZH:
            text = t2s(text)
            if not job.get("raw"):
                for w, cmu in req.get("lexicon", []):  # whole English words only, case-insensitive
                    text = re.sub(rf"(?<![A-Za-z]){re.escape(w)}(?![A-Za-z])", cmu, text, flags=re.I)
        inst, speed = job.get("instruct"), job.get("speed") or 1.0
        set_all_random_seed(job["seed"])
        t = time.time()
        if inst:
            mode = "instruct2"
            g = m.inference_instruct2(text, f"{SYS} {t2s(inst)}<|endofprompt|>", ref, stream=False, speed=speed)
        elif lang in ZH and ref_text:
            mode = "zero_shot"
            g = m.inference_zero_shot(text, f"{SYS}<|endofprompt|>{t2s(ref_text)}", ref, stream=False, speed=speed)
        else:  # no transcript, or not Chinese: the reference only sets the timbre
            mode = "cross_lingual"
            g = m.inference_cross_lingual(f"{SYS}<|endofprompt|>{text}", ref, stream=False, speed=speed)
        w = torch.cat([x["tts_speech"] for x in g], dim=1).squeeze(0).cpu().numpy()
        sf.write(job["out"], w, m.sample_rate)
        print(json.dumps({"event": "done", "job": {**job, "ok": True, "mode": mode, "model_text": text,
                                                   "sample_rate": m.sample_rate, "secs": round(time.time() - t, 2),
                                                   "audio_secs": round(len(w) / m.sample_rate, 2)}}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
