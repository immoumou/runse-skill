"""Validate a small, explicit release allowlist; never grade writing quality.

This intentionally checks paths and known sensitive shapes rather than claiming
to provide complete secret detection or legal review.
"""

from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
ALLOWED = {
    ".gitattributes", ".gitignore", "README.md", "LICENSE", "CONTRIBUTING.md", "SECURITY.md",
    "assets/runse-banner.svg", "assets/workflow.svg",
    "docs/SOURCES.md", "docs/RELEASE.md", "CHANGELOG.md",
    ".github/ISSUE_TEMPLATE/feedback.yml",
    "runse-skill/SKILL.md", "runse-skill/agents/openai.yaml",
    "runse-skill/references/full-rewrite.md",
    "runse-skill/references/negative-framing.md",
    "runse-skill/references/sentence-continuity.md",
    "runse-skill/references/editorial-rubric.md",
    "runse-skill/references/voice-spectrum.md",
    "runse-skill/references/revision-lab.md",
    "runse-skill/scripts/audit_prose.py",
    "runse-skill/scripts/scan_negative_framing.py",
    "scripts/validate_release.py",
}

SENSITIVE = {
    "absolute local path": re.compile(r"(?<![A-Za-z])[A-Za-z]:[/\\]"),
    "session identifier": re.compile(r"\b[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\b", re.I),
    "GitHub token shape": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}|\bgithub_pat_[A-Za-z0-9_]{20,}"),
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
}


def check():
    errors = []
    actual = set()
    for path in ROOT.rglob("*"):
        relative = path.relative_to(ROOT)
        if ".git" in relative.parts:
            continue
        if path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction()):
            errors.append(f"link/junction forbidden: {relative.as_posix()}")
        if path.is_file():
            actual.add(relative.as_posix())
    for name in sorted(actual - ALLOWED):
        errors.append(f"unreviewed file: {name}")
    for name in sorted(ALLOWED - actual):
        errors.append(f"missing file: {name}")
    for name in sorted(ALLOWED & actual):
        path = ROOT / name
        text = path.read_text(encoding="utf-8-sig")
        for label, pattern in SENSITIVE.items():
            if pattern.search(text):
                errors.append(f"{label}: {name} (inspect locally)")
        if path.suffix == ".py":
            compile(text, name, "exec")
        if path.suffix == ".svg":
            root = ET.fromstring(text)
            if root.tag != "{http://www.w3.org/2000/svg}svg":
                errors.append(f"invalid SVG: {name}")
            if re.search(r"<script\b|\bon\w+\s*=|(?:href|src)\s*=", text, re.I):
                errors.append(f"active/external SVG content: {name}")
        if path.suffix == ".md":
            for target in re.findall(r"\]\(([^)]+)\)", text):
                target = target.split("#", 1)[0].strip("<>")
                if not target or "://" in target or target.startswith("mailto:"):
                    continue
                resolved = (path.parent / target).resolve()
                if not resolved.is_relative_to(ROOT) or not resolved.exists():
                    errors.append(f"broken/escaping local link: {name} -> {target}")
            for target in re.findall(r'<img\s+[^>]*src="([^"]+)"', text):
                if "://" not in target and not (path.parent / target).is_file():
                    errors.append(f"missing image: {name} -> {target}")
    if (ROOT / "runse-skill/SKILL.md").is_file():
        skill = (ROOT / "runse-skill/SKILL.md").read_text(encoding="utf-8-sig")
        if not re.match(r"\A---\nname: runse-skill\ndescription: [^\n]+\nlicense: MIT\nmetadata:\n  version: \"\d+\.\d+\.\d+\"\n---\n", skill):
            errors.append("invalid skill frontmatter")
    flow = ROOT / "runse-skill/references/full-rewrite.md"
    if flow.is_file():
        ids = re.findall(r"(?m)^\|\s*(C\d\d)\s", flow.read_text(encoding="utf-8"))
        if ids != [f"C{i:02d}" for i in range(1, 11)]:
            errors.append("C01-C10 incomplete or duplicated")
    for name in ("audit_prose.py", "scan_negative_framing.py"):
        path = ROOT / "runse-skill/scripts" / name
        if path.is_file():
            for reference in re.findall(r'"reference": "([^"#]+)', path.read_text(encoding="utf-8")):
                if not (ROOT / "runse-skill" / reference).is_file():
                    errors.append(f"broken script repair reference: {name}")
    return errors


def main():
    try:
        errors = check()
    except (OSError, UnicodeError, SyntaxError, ET.ParseError) as exc:
        print(f"Release validation failed: {exc}", file=sys.stderr)
        return 1
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Release checks passed: {len(ALLOWED)} explicitly allowed files.")
    print("No claim of prose quality, complete secret detection or independent fidelity review.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
