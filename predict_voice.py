"""Run the bundled compact model on a local speech recording."""
import argparse
import json
from pathlib import Path

import torch

from voice.detector import predict

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    path = parser.parse_args().file
    with torch.inference_mode():
        print(json.dumps(predict(path.name, path.read_bytes()), indent=2))
