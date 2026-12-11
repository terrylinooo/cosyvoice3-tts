# Troubleshooting

| Symptom | Fix |
|---|---|
| openai-whisper fails to build | Setup installs `setuptools<81` for `pkg_resources` and builds without isolation. Rerun setup. |
| Model config fails to load | Rerun `setup --yes` to install missing `lightning` or `rich`. |
| `no frontend is avaliable` or CMU phonemes garble a line | Run setup without `--no-ttsfrd`. |
| `cannot import name 'make_tensordesc_args'` on XPU | Rerun `setup --device xpu --yes` to replace the old `triton` pulled in by openai-whisper with `triton-xpu`. |
| Generic PyTorch replaces XPU build | Rerun setup to pin torch and torchaudio in `xpu-constraints.txt` and install with `-c xpu-constraints.txt`. |
| The cpu runtime is not installed | Plan with `setup --device cpu` (or `xpu`, `cuda`), then rerun with `--yes`. |
| Raw WAV only | Install ffmpeg and generate again. |
| `--verify needs Whisper` or `transcribe` fails for missing Whisper | Run `setup --whisper` to see the plan, then `setup --whisper --yes`. |

## PyTorch cannot see the Intel GPU

Install the Intel compute runtime (Level Zero). On Arch, run `sudo pacman -S intel-compute-runtime`. Then rerun `setup --device xpu --yes`.

## GPU_NOT_VISIBLE inside an agent

If the GPU works in a terminal, the agent sandbox may be hiding its device nodes. Approve the command outside the sandbox or use `--device cpu`. In Codex, `python3 scripts/cosyvoice3_tts.py codex-rule` prints a persistent rule limited to this script. Review it, save it to `~/.codex/rules/cosyvoice3-tts.rules` if desired, then restart Codex. Claude Code needs no Codex rule.
