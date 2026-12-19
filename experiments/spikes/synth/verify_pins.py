"""Check the local synthesizer files against configs/synthesizers.yaml. Exit 1 on any missing file or wrong hash."""
import hashlib
import os
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]


def main():
    cfg = yaml.safe_load((ROOT / "configs" / "synthesizers.yaml").read_text())
    base = Path(os.environ.get("AGORA_SYNTH_DIR", cfg["models_dir"])).expanduser()
    bad = 0
    for s in cfg["synthesizers"]:
        for f in s["files"]:
            p = base / s["local_dir"] / f["name"]
            got = hashlib.file_digest(p.open("rb"), "sha256").hexdigest() if p.is_file() else "missing"
            ok = got == f["sha256"]
            bad += not ok
            print("ok  " if ok else "FAIL", s["name"], f["name"], "" if ok else got)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
