"""Install the reviewed skill files into one project. Standard library only."""

import argparse
import os
from pathlib import Path
import shutil
import sys

NAME = "qa-acceptance-gate"
ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "skills" / NAME
HOSTS = {"codex": ".agents", "antigravity": ".agents", "claude": ".claude", "kiro": ".kiro"}
FILES = (
    "SKILL.md", "agents/openai.yaml", "assets/report.md", "assets/defect.md",
    "references/coverage.md", "references/ui.md", "references/services.md",
    "references/triage.md", "references/decision.md",
)


def install(host, project):
    project = project.expanduser().resolve(strict=True)
    if not project.is_dir():
        raise NotADirectoryError(str(project))
    target = project / HOSTS[host] / "skills" / NAME
    for component in (target.parent.parent, target.parent, target):
        if component.is_symlink() or component.resolve() != component:
            raise ValueError(f"Refusing redirected path: {component}")

    sources = {name: SKILL / name for name in FILES}
    sources["LICENSE"] = ROOT / "LICENSE"
    for source in sources.values():
        if not source.is_file() or source.resolve() != source:
            raise ValueError(f"Missing or redirected source: {source}")

    if os.path.lexists(target):
        entries = list(target.rglob("*")) if target.is_dir() else []
        files = {p.relative_to(target).as_posix() for p in entries if p.is_file()}
        if (files == set(sources) and all(p.resolve() == p for p in entries)
                and all((target / name).read_bytes() == src.read_bytes()
                        for name, src in sources.items())):
            return f"Already installed: {target}"
        raise FileExistsError(f"Existing skill left unchanged: {target}")

    target.mkdir(parents=True, exist_ok=False)
    for name, source in sources.items():
        output = target / name
        output.parent.mkdir(parents=True, exist_ok=True)
        with source.open("rb") as reader, output.open("xb") as writer:
            shutil.copyfileobj(reader, writer)
    return f"Installed: {target}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", choices=sorted(HOSTS))
    parser.add_argument("project", type=Path, help="Existing project root")
    args = parser.parse_args()
    try:
        print(install(args.host, args.project))
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"Installation stopped: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
