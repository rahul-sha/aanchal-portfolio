#!/usr/bin/env python3
"""Fail when a change to what visitors see does not raise the site version.

The version is the text of <span id="site-version">vX.Y.Z</span> in index.html.
Raise the last number for a fix, the middle for a feature, the first for a redesign.

Run from the repository folder:  python3 scripts/check_version.py
It compares this branch with where it left origin/main.
"""
import re
import subprocess
import sys

VISIBLE = ("index.html", "app.js", "scene.js", "three.min.js", "img/", "media/", "Aanchal-Sharma-CV.pdf")
PATTERN = re.compile(r'id="site-version">v(\d+)\.(\d+)\.(\d+)<')


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout


def version(html):
    m = PATTERN.search(html)
    return tuple(int(n) for n in m.groups()) if m else None


def main():
    base = git("merge-base", "HEAD", "origin/main").strip()
    changed = [f for f in git("diff", "--name-only", base, "HEAD").splitlines() if f]
    visible = [f for f in changed if f.startswith(VISIBLE)]
    now = version(open("index.html", encoding="utf-8").read())
    if now is None:
        print("FAIL: index.html has no <span id=\"site-version\">vX.Y.Z</span>.")
        return 1
    if not visible:
        print("OK: no visible files changed; version stays v%d.%d.%d." % now)
        return 0
    try:
        before = version(git("show", base + ":index.html"))
    except subprocess.CalledProcessError:
        before = None
    if before is not None and now <= before:
        print("FAIL: visible files changed (%s) but the version is still v%d.%d.%d." % (", ".join(visible), *now))
        print("Raise it in index.html: last number for a fix, middle for a feature, first for a redesign.")
        return 1
    print("OK: version raised to v%d.%d.%d for %s." % (*now, ", ".join(visible)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
