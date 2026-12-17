"""Validate the public skill package and exercise its project installer."""

from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(ROOT))
from install import FILES, HOSTS, NAME, SKILL  # noqa: E402

expected = {"codex": ".agents", "antigravity": ".agents", "claude": ".claude", "kiro": ".kiro"}


def check(ok, context):
    if not ok:
        raise SystemExit(f"FAIL: {context}")


def invoke(host, project, code=0):
    result = subprocess.run([sys.executable, str(ROOT / "install.py"), host, str(project)],
                            capture_output=True, text=True, timeout=12)
    check(result.returncode == code, (host, result.stderr, result.stdout))


def exercise():
    with TemporaryDirectory() as workspace:
        base = Path(workspace)
        for host, directory in expected.items():
            project = base / (host + " project")
            project.mkdir()
            invoke(host, project)
            dest = project / directory / "skills" / NAME
            for name in FILES:
                check((dest / name).read_bytes() == (SKILL / name).read_bytes(), name)
            check((dest / "LICENSE").read_bytes() == (ROOT / "LICENSE").read_bytes(), host)
            invoke(host, project)
            if host == "codex":
                invoke("antigravity", project)
            manifest = dest / "SKILL.md"
            original = manifest.read_bytes() + b"\n"
            manifest.write_bytes(original)
            invoke(host, project, 1)
            check(manifest.read_bytes() == original, f"overwrote local changes for {host}")
        invoke("codex", base / "missing", 1)
        invoke("unknown", base, 2)
        check(not (base / "missing").exists(), "unexpected project creation")


def validate():
    check(HOSTS == expected, "host mapping")
    check({p.relative_to(SKILL).as_posix() for p in SKILL.rglob("*") if p.is_file()} == set(FILES),
          "skill contents must match installer allowlist")
    entry = (SKILL / "SKILL.md").read_text(encoding="utf8")
    check(entry.startswith(f"---\nname: {NAME}\ndescription: ") and "\n---\n" in entry, "manifest")
    for path in FILES:
        if path.endswith(".md") and path != "SKILL.md":
            check(f"({path})" in entry, f"unreachable {path}")
    docs = [ROOT / p for p in ("README.md", "README.zh-CN.md", "LICENSE")]
    docs.extend(ROOT / "docs" / f"{name}.md" for name in expected)
    docs.extend(SKILL / name for name in FILES)
    for path in docs:
        text = path.read_text(encoding="utf8")
        check(text.strip(), path)
        check(not re.search(r"(?i)(?:github_pat_|gh[pousr]_|sk-)[\w-]{16,}|-----BEGIN [\w ]*PRIVATE KEY|[a-z]:[\\/]Users[\\/]|(?<!\d)1[3-9]\d{9}(?!\d)", text), f"review sensitive text in {path}")
        for ref in re.findall(r"\]\(([^)]+)\)", text):
            if ref.startswith(("https://", "#")):
                continue
            resolved = (path.parent / ref.split("#")[0]).resolve()
            check(ROOT in resolved.parents and resolved.is_file(), (path, ref))
    exercise()
    print("OK: public manifest, links, file list, 4 host paths, repeat installs and conflict protection")


if __name__ == "__main__":
    validate()
