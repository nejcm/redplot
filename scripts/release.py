#!/usr/bin/env python3
"""Releases what the Conventional Commits since the last tag ask for.

usage: scripts/release.py            print the next version and its notes, and change nothing
       scripts/release.py publish    commit, tag, push and publish it; only the Release workflow runs this
       scripts/release.py commits    fail if a commit that is not on origin/main breaks the convention
       scripts/release.py test       check the rules for versions and notes, and the file edits on a copy
"""
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = {"feat": "Added", "fix": "Fixed", "perf": "Changed", "revert": "Changed"}
TYPES = [*SECTIONS, "docs", "test", "ci", "build", "chore", "style", "refactor"]
SUBJECT = re.compile(rf"({'|'.join(TYPES)})(?:\([^()]+\))?(!?): (\S.*)")
BREAKING = re.compile(r"^BREAKING[ -]CHANGE:(.*?)(?=\n\s*\n|\n[\w-]+(?:: | #)|\Z)", re.M | re.S)
FILES = ["core/package.blood", "ui/package.blood", "CHANGELOG.md", "README.md", "docs/get-started.md"]
BOT = ["-c", "user.name=github-actions[bot]", "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com"]


def run(*args, **options):
    return subprocess.run(args, cwd=ROOT, check=True, stdout=subprocess.PIPE, encoding="utf-8", errors="replace", **options).stdout.rstrip("\n")


def git(*args):
    return run("git", *args)


def messages(since):
    return [m for m in git("log", "-z", "--reverse", "--no-merges", "--format=%s%n%b", f"{since}..HEAD").split("\0") if m]


def sentence(text):
    text = " ".join(text.split())
    return text[0].upper() + text[1:] + ("" if text[-1] in ".!?…" else ".")


def changes(commits):
    for commit in commits:
        subject, _, body = commit.partition("\n")
        match = SUBJECT.fullmatch(subject)
        if not match:
            continue
        kind, mark, text = match.groups()
        note = BREAKING.search(body)
        breaking = bool(mark or note)
        if breaking or kind in SECTIONS:
            line = sentence(text) + (" " + sentence(note[1]) if note and note[1].strip() else "")
            yield "Changed" if breaking else SECTIONS[kind], breaking, line


def next_version(version, found):
    major, minor, patch = map(int, version.split("."))
    if any(b for _, b, _ in found):
        return f"{major + 1}.0.0"
    if any(section == "Added" for section, _, _ in found):
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"


def notes(found):
    parts = []
    for title in ("Added", "Changed", "Fixed"):
        lines = [f"- {line}" for section, _, line in found if section == title]
        if lines:
            parts.append(f"### {title}\n\n" + "\n".join(lines))
    return "\n\n".join(parts)


def section(changelog, version):
    found = re.search(rf"^## {re.escape(version)} \([^)]*\)\n\n(.*?)(?=\n+## |\Z)", changelog, re.M | re.S)
    if not found:
        sys.exit(f"release: CHANGELOG.md has no section for {version}")
    return found[1].strip()


def last_tag(commit):
    tags = git("tag", "--merged", commit, "--sort=-v:refname").split("\n")
    return next(tag for tag in tags if re.fullmatch(r"v\d+\.\d+\.\d+", tag))


def pending():
    tag = last_tag("HEAD")
    found = list(changes(messages(tag)))
    return (next_version(tag[1:], found), notes(found)) if found else None


def replace(file, pattern, new, count=1):
    path = ROOT / file
    text, n = re.subn(pattern, new, path.read_text(encoding="utf-8"))
    if n != count:
        sys.exit(f"release: {file} has {n} places like {pattern}, not {count}")
    path.write_text(text, encoding="utf-8")


def edit(version, text):
    today = datetime.now(timezone.utc).date()
    toolchain = re.search(r'toolchain: "(.+?)"', (ROOT / "workspace.blood").read_text(encoding="utf-8"))[1]
    for file in FILES[:2]:
        replace(file, r'version: "[^"]*"', f'version: "{version}"')
    replace("CHANGELOG.md", r"\A# Changelog\n", lambda m: f"{m[0]}\n## {version} ({today})\n\n{text}\n")
    replace("README.md", r'(redplot\.git", tag: )"[^"]*"', rf'\1"v{version}"', 2)
    for file in FILES[3:]:
        # The part before "or" drops a second Blood version that the last release still took.
        replace(file, r"redplot \d+\.\d+ (needs \[Blood\]\(\S+\) )(?:\S+ or )?(\**)\d+\.\d+\.\d+", rf"redplot {version.rpartition('.')[0]} \g<1>\g<2>{toolchain}")


def fetch():
    git("fetch", "--quiet", "--tags", "origin", "+refs/heads/main:refs/remotes/origin/main")
    return git("rev-parse", "origin/main")


def publish_page(tag):
    if subprocess.run(["gh", "release", "view", tag], cwd=ROOT, stdout=subprocess.DEVNULL).returncode == 0:
        return
    text = section(git("show", f"{tag}:CHANGELOG.md"), tag[1:])
    print(run("gh", "release", "create", tag, "--verify-tag", "--title", f"redplot {tag[1:]}", "--notes-file", "-", input=text))


def publish():
    base = git("rev-parse", "HEAD")
    tip = fetch()
    # An earlier run may have stopped between the push and the page.
    publish_page(last_tag("origin/main"))
    if tip != base:
        return print("release: main has moved past the commit this run checked, nothing pushed")
    release = pending()
    if not release:
        return print("release: no commit since the last tag asks for a release")
    version, text = release
    tag = f"v{version}"
    edit(version, text)
    git(*BOT, "commit", "--quiet", "-m", f"chore(release): {tag} [skip ci]", "--", *FILES)
    print(run("scripts/check-release.sh", tag))
    git(*BOT, "tag", "-a", tag, "-m", f"redplot {version}")
    subprocess.run(["git", "push", "--atomic", "origin", "HEAD:refs/heads/main", f"refs/tags/{tag}"], cwd=ROOT)
    tip = fetch()
    if tip == git("rev-parse", "HEAD"):
        publish_page(tag)
    elif tip == base:
        sys.exit("release: the push failed")
    else:
        print("release: main moved meanwhile, nothing pushed")


def check_commits():
    subjects = [message.partition("\n")[0] for message in messages("origin/main")]
    bad = [subject for subject in subjects if not SUBJECT.fullmatch(subject)]
    if bad:
        sys.exit(f"release: these commit subjects are not \"type: text\" or \"type(scope): text\", with a type of {', '.join(TYPES)}:\n" + "\n".join(f"  {subject!r}" for subject in bad))


def test():
    def result(version, *commits):
        found = list(changes(commits))
        return next_version(version, found) if found else None

    cases = [
        ("0.9.0", ["fix: a", "feat(ui): b"], "0.10.0"),
        ("0.9.1", ["fix: a", "docs: b"], "0.9.2"),
        ("1.2.3", ["perf: a"], "1.2.4"),
        ("1.2.3", ["revert: a"], "1.2.4"),
        ("0.9.1", ["fix!: a"], "1.0.0"),
        ("0.9.1", ["fix: a\n\nBREAKING CHANGE: b"], "1.0.0"),
        ("1.2.3", ["refactor(core)!: a"], "2.0.0"),
        ("1.2.3", ["fix: a\nWhy.\n\nBREAKING CHANGE: b"], "2.0.0"),
        ("1.2.3", ["fix: a\n\nBREAKING CHANGE:  \n\nb"], "2.0.0"),
        ("1.2.3", ["fix: a\n\nBREAKING CHANGE:"], "2.0.0"),
        ("1.2.3", ["docs: a", "chore: b", "Feat: c", "feat:d", "feature: e", "Add f"], None),
    ]
    for version, commits, want in cases:
        got = result(version, *commits)
        assert got == want, f"{version} with {commits} gives {got}, not {want}"

    got = notes(list(changes(["fix: \\1 `a` stays.", "feat: show b", "perf: c\n\nBREAKING CHANGE: use d\ninstead\nRefs: #1", "docs: e"])))
    want = "### Added\n\n- Show b.\n\n### Changed\n\n- C. Use d instead.\n\n### Fixed\n\n- \\1 `a` stays."
    assert got == want, got
    got = section(f"# Changelog\n\n## 0.2.0 (2026-01-02)\n\n{want}\n\n## 0.1.0 (2026-01-01)\n\n- F.\n", "0.2.0")
    assert got == want, got

    global ROOT
    real = ROOT
    with tempfile.TemporaryDirectory() as copy:
        ROOT = Path(copy)
        for file in ["workspace.blood", *FILES]:
            (ROOT / file).parent.mkdir(exist_ok=True)
            shutil.copy(real / file, ROOT / file)
        edit("98.7.6", want)
        for file in FILES:
            assert "98.7" in (ROOT / file).read_text(encoding="utf-8"), f"{file} does not name the new version"
        got = section((ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), "98.7.6")
        assert got == want, got
    print("release: the rules hold")


def show():
    release = pending()
    print("v{}\n\n{}".format(*release) if release else "release: no commit since the last tag asks for a release")


modes = {(): show, ("publish",): publish, ("commits",): check_commits, ("test",): test}
if tuple(sys.argv[1:]) not in modes:
    sys.exit(__doc__)
modes[tuple(sys.argv[1:])]()
