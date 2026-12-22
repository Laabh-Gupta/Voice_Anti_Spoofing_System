# Voice Anti-Spoofing System

[Try Trace](https://anti-spoofing.netlify.app/) · [Voice web app](https://github.com/Laabh-Gupta/Voice-Anti-Spoofing-Web-App) · [Unified backend](https://github.com/Laabh-Gupta/Anti-Spoofing) · [Baseline artifacts](https://huggingface.co/LaabhGupta/voice-antispoofing)

This repository contains the compact speech CNN used by Trace, its training and evaluation scripts, and the earlier CNN and Vision Transformer notebooks. The model looks for signs of speech synthesis. Re-recording, compression, microphones, unfamiliar languages and new synthesis systems can change the result.

## Check a recording

Use Python 3.12 or 3.13. Create a virtual environment with `python -m venv .venv`, activate it and run these commands from the repository root. The bundled [compact checkpoint](voice/compact.pth) works offline.

```sh
python -m pip install torch==2.8.0 torchaudio==2.8.0 torchvision==0.23.0 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
python predict_voice.py "FakeVsRealDataset(for-original)/testing/real/file1.wav"
```

For an RTX 3050 with a compatible driver use `cu126` in place of `cpu` in the index URL. Use WAV, FLAC or MP3 speech lasting 1–180 seconds. The classifier averages non-silent two-second windows across the file. Read `verdict` and `reason` first. A weak signal cannot establish authenticity.

## Training and evaluation

Obtain the [Fake or Real dataset](https://www.kaggle.com/datasets/mohammedabdeldayem/the-fake-or-real-dataset) under its applicable terms. The repository contains a few examples. Full evaluation needs both complete domains. Each input directory must contain `training`, `validation` and `testing`, each with `fake` and `real` subfolders.

```sh
python prepare_baseline.py
python train_voice.py --original "FakeVsRealDataset(for-original)" --rerecorded "FakeVsRealDataset(for-rerec)/for-rerecorded"
python train_voice.py --evaluate-only
```

Preparation verifies the baseline SHA-256 and copies or downloads it for comparison. Training uses seed 42, 12,000 clips, 2,000 validation clips, batch size 32 and 12 epochs. It excludes exact byte duplicates across splits, normalizes log-mel features, applies time and frequency masking and chooses the checkpoint by the lower validation balanced accuracy across domains. The best epoch was 10. The original run peaked at 200 MiB of allocated GPU tensors.

The default output directory is `runs/voice`. Use `--out` to preserve an earlier experiment. Evaluation uses the generated checkpoint if present and otherwise uses the bundled one. Pass the same data paths to both commands if you change them. See [training history](results/training.json) and [test counts](results/test.json).

| Test domain | Clips | Baseline first 4 s | Compact CNN | Real flagged fake | Synthetic missed |
|---|---:|---:|---:|---:|---:|
| Original | 4,634 | 71.23% | 80.24% | 34 / 2,264 | 901 / 2,370 |
| Re-recorded | 816 | 50.74% | 59.44% | 22 / 408 | 309 / 408 |

Model columns show balanced accuracy at a forced threshold of 0.5. Error counts refer to the compact model. The app also abstains on uncertain results. The large drop from validation and the high number of missed re-recordings make speaker, generator and codec holdouts a priority. See the [evaluation and reproduction instructions](https://github.com/Laabh-Gupta/Anti-Spoofing/blob/main/EVALUATION.md).

## Earlier research

[Initial exploration](FakeVsReal_1.ipynb), [dataset sampling](SamplingDataset.ipynb), [CNN and ViT comparison](FakeVsReal_2.ipynb) and [fine-tuning](FakeVsReal_2_FineTunning.ipynb) document earlier four-second, 128-bin mel experiments. Install JupyterLab, scikit-learn, matplotlib and tqdm for notebook work and review local paths first. The fine-tuning notebook targets a smaller prototyping dataset. Its saved results come from a different run.

| Original project model | Author-reported test accuracy |
|---|---:|
| Fine-tuned baseline CNN | 99.51% |
| Fine-tuned deeper CNN | 99.63% |
| Fine-tuned ViT | 99.75% |

The original final evaluation artifact is unavailable here. These historical results do not measure the current service. The Baseline and ViT web folders preserve earlier demos. Use the [current voice service](https://voiceantispoofing.netlify.app/) for new checks.

![Earlier voice interface](Assets/image.png)

[MIT license](LICENCE).
