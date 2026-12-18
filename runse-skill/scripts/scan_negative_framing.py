"""Locate Chinese negative-framing candidates; never rewrite or score authorship.

Usage: python scan_negative_framing.py draft.md [another.md ...]
Results include lexical false positives and protected literals for human review.
An empty result does not establish semantic completeness or prose quality.
Surface hints describe matched character strings, not permission to ignore them.
Exit status: 0 completed, 1 input read/encoding error, 2 invalid arguments.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


CUES = re.compile(
    r"不|没|未|无|非|勿|莫|别|甭|拒绝|禁止|避免|缺少|缺乏|"
    r"难以|尚待|有待|仅限|止于|除外|只能|而是|看似|表面上|却|否|不足"
)

# Only literal spans; this is not segmentation or a semantic classification.
SURFACE_TOKENS = (
    ("是否", "question_word_shape"),
    ("能否", "question_word_shape"),
    ("区别", "lexical_word_shape"),
    ("分别", "lexical_word_shape"),
    ("特别", "lexical_word_shape"),
    ("个别", "lexical_word_shape"),
    ("识别", "lexical_word_shape"),
)


def surface_hint(line: str, start: int, end: int) -> dict | None:
    for token, kind in SURFACE_TOKENS:
        for span in re.finditer(re.escape(token), line):
            if span.start() <= start and end <= span.end():
                return {"kind": kind, "text": token, "column": span.start() + 1}
    return None


def scan(text: str) -> list[dict]:
    found = []
    fence = None
    for line_no, line in enumerate(text.splitlines(), 1):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if marker and (fence is None or (
            marker.group(1)[0] == fence[0]
            and len(marker.group(1)) >= fence[1]
            and not marker.group(2).strip()
        )):
            token = marker.group(1)
            if fence is None:
                fence = (token[0], len(token))
            else:
                fence = None
            continue
        inline = [(m.start(), m.end()) for m in re.finditer(r"(`+)(.+?)\1", line)]
        for match in CUES.finditer(line):
            zone = "prose_candidate"
            if fence:
                zone = "protected_code"
            elif any(a <= match.start() < b for a, b in inline):
                zone = "inline_literal_candidate"
            found.append({
                "line": line_no,
                "column": match.start() + 1,
                "cue": match.group(),
                "context": line[max(0, match.start() - 60):match.end() + 80],
                "zone": zone,
                "surface_hint": surface_hint(line, match.start(), match.end()),
                "reference": "references/negative-framing.md",
            })
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", type=Path, nargs="+")
    args = parser.parse_args()
    documents = []
    try:
        for path in args.paths:
            documents.append({
                "path": str(path),
                "candidates": scan(path.read_text(encoding="utf-8-sig")),
            })
    except (OSError, UnicodeError) as exc:
        print(f"{parser.prog}: {exc}", file=sys.stderr)
        return 1
    print(json.dumps({
        "schema": "runse-negative-candidates-0.2",
        "purpose": "candidate discovery, not prose acceptance or an AI score",
        "hint_policy": "Literal word shapes only; raw candidates are never suppressed. Restrictions, reversals and definitions require contextual review.",
        "documents": documents,
    }, ensure_ascii=False, indent=2))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
