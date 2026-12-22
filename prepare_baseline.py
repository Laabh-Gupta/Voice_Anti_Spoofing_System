"""Stage pinned weights once. Inference never needs a Hub connection."""
import hashlib
import os
import shutil
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
MODELS = Path(os.environ.get("MODEL_DIR") or ROOT / "models")
VOICE = ROOT
FILES = [
    ("LaabhGupta/voice-antispoofing", "12d03948ff14100720ff1d8d9101922c7c557703",
     "baseline_cnn_finetuned.pth", VOICE, "579c8a6f63e83030c8e60b090d7db560ae60dfe009c8a6478bae4799ef462a12"),
]


def valid(path, digest):
    if not path.is_file():
        return False
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() == digest


def stage(directory, files):
    for repo, revision, name, source, digest in files:
        output = directory / name
        output.parent.mkdir(parents=True, exist_ok=True)
        if valid(output, digest):
            continue
        temp = output.with_suffix(output.suffix + ".part")
        if source and valid(source / name, digest):
            print("Copying", name)
            shutil.copyfile(source / name, temp)
        else:
            print("Downloading", name)
            url = f"https://huggingface.co/{repo}/resolve/{revision}/{name}"
            with urlopen(url, timeout=60) as response, temp.open("wb") as f:
                shutil.copyfileobj(response, f)
        if not valid(temp, digest):
            raise ValueError(f"Checksum mismatch for {name}")
        temp.replace(output)


if __name__ == "__main__":
    stage(MODELS, FILES)
