"""The standalone synthesizer checks pass their own self-check against a fake server and import nothing from the repo."""
import ast
from pathlib import Path

from experiments.spikes.synth import checks


def test_demo():
    checks.demo()


def test_standalone():
    tree = ast.parse(Path(checks.__file__).read_text())
    mods = {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)} | {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    assert not any(m.startswith(("experiments", "router", "yaml")) for m in mods), mods
