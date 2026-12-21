"""SETUP-02: the annotated tag prereg-baseline exists and the spec at HEAD equals the tagged spec.

A later spec change is a registered deviation: record it and update this test in the same commit.
"""
import subprocess


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True)


def test_tag_is_annotated():
    assert git("cat-file", "-t", "prereg-baseline").stdout.strip() == "tag"


def test_spec_equals_tagged_spec():
    assert git("diff", "--quiet", "prereg-baseline", "--", "PROJECT.md").returncode == 0


def test_lock_files_are_in_the_tagged_tree():
    for path in ("configs/models.lock.yaml", "configs/synthesizers.yaml"):
        assert git("cat-file", "-e", f"prereg-baseline:{path}").returncode == 0
