"""Locate prose candidates; never rewrite, grade naturalness, or infer authorship.

Usage: python audit_prose.py [--read-through] article.md [another.md ...]
Reads UTF-8 Markdown and prints JSON. Does not write files or use the network.
Exit status: 0 completed, 1 input read/encoding error, 2 invalid arguments.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


REFERENCE_HEADING = re.compile(
    r"^#{1,6}\s+(?:参考资料|参考文献|主要参考资料|文末参考资料|References|Sources)\s*$",
    re.I,
)
LINK = re.compile(r"(?<!!)\[([^\]]+)\]\((https?://[^)]+)\)")
URL = re.compile(r"https?://[^\s<>]+")


def paragraphs(text: str, *, headings: list[tuple[int, str]] | None = None):
    pending: list[str] = []
    start = 0
    fence: tuple[str, int] | None = None
    reference_level: int | None = None
    for line_no, line in enumerate(text.splitlines(), 1):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if marker and (fence is None or (
            marker.group(1)[0] == fence[0]
            and len(marker.group(1)) >= fence[1]
            and not marker.group(2).strip()
        )):
            if pending:
                yield start, "\n".join(pending)
                pending = []
            token = marker.group(1)
            if fence is None:
                fence = (token[0], len(token))
            else:
                fence = None
            continue
        if fence:
            continue
        heading = re.match(r"^(#{1,6})\s+", line)
        if heading and reference_level is not None and len(heading.group(1)) <= reference_level:
            reference_level = None
        if heading and REFERENCE_HEADING.match(line.strip()):
            reference_level = len(heading.group(1))
        if heading and reference_level is None and headings is not None:
            headings.append((line_no, line.strip()))
        protected = (
            reference_level is not None
            or re.match(r"^\s*\[\^[^\]]+\]:", line)
            or re.match(r"^\s*(?:#{1,6}\s|>|\||!\[|[-*+]\s|\d+[.)]\s)", line)
            or line.startswith(("    ", "\t"))
            or line.strip() in ("---", "***", "___")
        )
        if not line.strip() or protected:
            if pending:
                yield start, "\n".join(pending)
                pending = []
            continue
        if not pending:
            start = line_no
        pending.append(line)
    if pending:
        yield start, "\n".join(pending)


def read_through(text: str) -> list[dict]:
    """Section seams for a human editor. Keep empty sections and original line numbers."""
    headings: list[tuple[int, str]] = []
    # Consume the iterator once so headings use the same exclusions as prose.
    blocks = list(paragraphs(text, headings=headings))
    result = []
    cursor = 0
    if blocks and (not headings or blocks[0][0] < headings[0][0]):
        headings.insert(0, (0, ""))
    for i, (line, heading) in enumerate(headings):
        end = headings[i + 1][0] if i + 1 < len(headings) else float("inf")
        start = cursor
        while cursor < len(blocks) and blocks[cursor][0] < end:
            cursor += 1
        edges = []
        for index in sorted({start, cursor - 1}) if cursor > start else ():
            number, body = blocks[index]
            edges.append({"line": number, "text": body})
        result.append({"heading_line": line or None, "heading": heading,
                       "paragraph_count": cursor - start, "edges": edges})
    return result


def audit(text: str) -> dict:
    found = []
    units = list(paragraphs(text))
    for paragraph_no, (line_no, raw) in enumerate(units, 1):
        clean = re.sub(r"(`+)(.+?)\1", "", raw)
        links = list(LINK.finditer(clean))
        clean = LINK.sub(r"\1", clean)
        bare_urls = list(URL.finditer(clean))
        clean = URL.sub("", clean)
        first = re.split(r"[。！？!?]", clean, maxsplit=1)[0].strip()
        if first and not re.search(r"[，,；;：:—（）()]", first):
            found.append({
                "kind": "opening_without_internal_break",
                "line": line_no,
                "paragraph": paragraph_no,
                "text": first,
                "review": "连读整个句群；无句内停顿只是候选，清楚的独立首句可保留，勿为消除命中加逗号。",
                "reference": "references/sentence-continuity.md",
            })
        label = re.match(r"^\s*(?:图|表)\s*[0-9一二三四五六七八九十]+(?:[.-]\d+)*\s*[：:]", clean)
        for match in re.finditer(r"[：:]", clean):
            found.append({
                "kind": "colon_in_prose",
                "line": line_no + clean[:match.start()].count("\n"),
                "paragraph": paragraph_no,
                "text": clean,
                "review": "查是否解释性连接、真实列表、时刻或直接引语；不自动替换。",
                "reference": "references/full-rewrite.md",
                "surface_hint": "figure_or_table_label_shape" if label and match.start() == label.end() - 1 else None,
            })
        if links or bare_urls:
            found.append({
                "kind": "external_link_in_body",
                "line": line_no,
                "paragraph": paragraph_no,
                "text": raw,
                "review": "公众号引用按当前约定转为脚注标号及文末来源；核对支持关系。",
                "reference": "references/editorial-rubric.md",
            })
    return {
        "purpose": "candidate discovery only; no prose acceptance or AI score",
        "paragraphs_inspected": len(units),
        "findings": found,
    }


FINDING_KINDS = frozenset({
    "opening_without_internal_break", "colon_in_prose", "external_link_in_body",
})


def parse_kinds(value: str) -> frozenset[str]:
    kinds = [part.strip() for part in value.split(",")]
    kinds = ["external_link_in_body" if kind == "external_link" else kind for kind in kinds]
    invalid = set(kinds) - FINDING_KINDS
    if invalid:
        raise argparse.ArgumentTypeError(
            "unknown or empty kind: " + ", ".join(sorted(repr(kind) for kind in invalid))
            + "; choose from " + ", ".join(sorted(FINDING_KINDS))
        )
    return frozenset(kinds)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--kind", type=parse_kinds, help="comma-separated finding kinds; default: all")
    parser.add_argument("--read-through", action="store_true",
                        help="include headings and full first/last prose paragraphs for local review")
    args = parser.parse_args()
    try:
        documents = []
        for path in args.paths:
            source = path.read_text(encoding="utf-8-sig")
            document = {"path": str(path), **audit(source)}
            if args.read_through:
                document["read_through"] = read_through(source)
            documents.append(document)
    except (OSError, UnicodeError) as exc:
        print(f"{parser.prog}: {exc}", file=sys.stderr)
        return 1
    if args.kind is not None:
        for document in documents:
            document["findings"] = [item for item in document["findings"] if item["kind"] in args.kind]
    print(json.dumps({
        "schema": "runse-prose-candidates-1",
        "documents": documents,
    }, ensure_ascii=False, indent=2))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
