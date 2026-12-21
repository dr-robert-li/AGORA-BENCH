"""Check local model files against configs/synthesizers.yaml and configs/models.lock.yaml (SETUP-01).

Exit 1 on any missing file or wrong hash. --fast checks existence and size only where a size is pinned.
"""
import hashlib
import os
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
LOCKS = [("synthesizers.yaml", "synthesizers", "AGORA_SYNTH_DIR"), ("models.lock.yaml", "citizens", "AGORA_MODELS_DIR")]


def main():
    fast = "--fast" in sys.argv
    bad = 0
    for fname, key, env in LOCKS:
        cfg = yaml.safe_load((ROOT / "configs" / fname).read_text())
        base = Path(os.environ.get(env, cfg["models_dir"])).expanduser()
        for s in cfg[key]:
            for f in s["files"]:
                p = base / s["local_dir"] / f["name"]
                if not p.is_file():
                    got, ok = "missing", False
                elif fast and "size" in f:
                    got = p.stat().st_size
                    ok = got == f["size"]
                else:
                    got = hashlib.file_digest(p.open("rb"), "sha256").hexdigest()
                    ok = got == f["sha256"]
                bad += not ok
                print("ok  " if ok else "FAIL", s["name"], f["name"], "" if ok else got)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
