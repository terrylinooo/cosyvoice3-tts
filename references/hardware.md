# Hardware and devices

| Device | Hardware | Environment |
|---|---|---|
| `cpu` | x86-64 CPU | `.venv`, PyTorch 2.3.1 CPU |
| `cpu` | macOS, Apple Silicon or Intel | `.venv`, PyTorch from PyPI. See [macOS](#macos). |
| `xpu` | Intel GPU, including integrated graphics | `.venv-xpu`, PyTorch XPU and [Level Zero](troubleshooting.md#pytorch-cannot-see-the-intel-gpu) |
| `cuda` | NVIDIA GPU | `.venv`, upstream `repo/requirements.txt` |

Setup uses Python 3.10 for the Linux x86-64 ttsfrd wheels. CPU or CUDA can coexist with XPU. CPU and CUDA share `.venv`.

## macOS

Apple Silicon and Intel Macs use the `cpu` device. Install Xcode Command Line Tools (git and a compiler for `pyworld`) and the Homebrew tools, then run setup.

```
xcode-select --install
brew install uv ffmpeg
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py setup
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py setup --yes
```

Setup installs PyTorch 2.3.1 from PyPI on Apple Silicon and 2.2.2, the last release for Intel Macs, on Intel. ttsfrd ships Linux x86-64 wheels only, so macOS setup skips it: the wetext frontend normalizes numbers and abbreviations, OpenCC converts Traditional Chinese, and `--lexicon` is off.

## Measured speed

Same 8-second Chinese line on an Intel Core Ultra 5 322 laptop without an NVIDIA GPU.

| Device | Generation | Model load |
|---|---|---|
| CPU (6 cores) | 34 s | about 8 s |
| Intel GPU (PyTorch XPU) | 17.7 s | about 52 s |

Typical XPU lines took about 15 s. The first generation compiles kernels and takes a few seconds longer. With both runtimes installed, `clone --device auto` (default) uses XPU at three total takes or more, and CPU or CUDA for smaller requests. With only XPU installed, it uses XPU for any batch size. Setup's `--device auto` uses the recommendation from `doctor`.

Check XPU access with this command.

```
~/.local/share/cosyvoice3-tts/.venv-xpu/bin/python -c "import torch; print(torch.xpu.is_available(), torch.xpu.get_device_name(0))"
```

Expected output on the test laptop was `True Intel(R) Graphics`.

## Downloads and locations

- Runtime, environments and models go in `~/.local/share/cosyvoice3-tts`. Set `COSYVOICE3_HOME` to override it. An existing v0.1 directory at `~/tts/cosyvoice3-tts` takes precedence over the default.
- The full model is 9.8 GB. Setup skips TensorRT, batch inference and RL files in the base download (5.1 GB), then adds RL weights (about 2 GB) unless you pass `--no-rl`. PyTorch XPU packages take several GB.
- `--model` or `COSYVOICE3_MODEL` selects a model folder name or path. The flag takes precedence.
- `setup --whisper` adds Whisper large-v3 (about 3 GB) to `~/.cache/huggingface`. Set `HF_HOME` to override it.
