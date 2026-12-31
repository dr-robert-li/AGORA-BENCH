"""SETUP-02: the pre-registration tags exist and the spec at HEAD equals the latest tagged spec.

A later spec change is a registered deviation: record it and update this test in the same commit.
"""
import subprocess

TAGS = ("prereg-baseline", "prereg-amendment-2", "prereg-amendment-3", "prereg-amendment-4", "prereg-amendment-5")  # in order; the last one is in force


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True)


def test_tags_are_annotated_and_in_order():
    assert all(git("cat-file", "-t", t).stdout.strip() == "tag" for t in TAGS)
    assert all(git("merge-base", "--is-ancestor", *p).returncode == 0 for p in zip(TAGS, TAGS[1:]))


def test_spec_equals_tagged_spec():
    assert git("diff", "--quiet", TAGS[-1], "--", "PROJECT.md").returncode == 0


def test_lock_files_are_in_the_tagged_tree():
    for path in ("configs/models.lock.yaml", "configs/synthesizers.yaml"):
        assert git("cat-file", "-e", f"prereg-baseline:{path}").returncode == 0
