#!/usr/bin/env python3
"""Health check (Lint) for the Obsidian/Quartz paper knowledge base.

Checks:
  1. Broken [[wikilinks]] pointing to non-existent notes.
  2. Broken local Markdown image links.
  3. Orphan concept cards not linked from any paper note.
  4. Missing YAML frontmatter title/date.
"""

import pathlib
import re
import sys


WIKILINK_RE = re.compile(r"\[\[([^\]|#\\]+)(?:\\?[|#][^\]]*)?\]\]")
IMG_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")


def main() -> None:
  content_dir = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("content")
  if not content_dir.exists():
    print(f"ERROR: content directory not found: {content_dir}", file=sys.stderr)
    sys.exit(1)

  md_files = sorted(content_dir.rglob("*.md"))
  valid_targets: set[str] = set()
  for f in md_files:
    rel = f.relative_to(content_dir).with_suffix("").as_posix()
    valid_targets.add(rel)
    valid_targets.add(f.stem)

  errors: list[str] = []
  warnings: list[str] = []
  referenced_concepts: set[str] = set()

  for f in md_files:
    text = f.read_text(encoding="utf-8")
    rel_f = f.relative_to(content_dir).as_posix()

    if not text.startswith("---\n"):
      warnings.append(f"[frontmatter] {rel_f}: missing YAML frontmatter")

    # Strip fenced code blocks before checking links
    cleaned = re.sub(r"```[\s\S]*?```", "", text)

    for match in WIKILINK_RE.finditer(cleaned):
      target = match.group(1).strip()
      if target not in valid_targets:
        errors.append(f"[broken wikilink] {rel_f} -> [[{target}]]")
      else:
        if target.startswith("concepts/"):
          referenced_concepts.add(target.split("/", 1)[1])
        elif f.parent.name in {"image-generation", "image-editing", "llm", "multimodal", "papers"}:
          referenced_concepts.add(target)

    for match in IMG_RE.finditer(cleaned):
      img_ref = match.group(1).strip()
      if img_ref.startswith(("http://", "https://")):
        continue
      resolved = (f.parent / img_ref).resolve()
      if not resolved.exists():
        errors.append(f"[broken image] {rel_f} -> {img_ref}")

  concepts_dir = content_dir / "concepts"
  if concepts_dir.exists():
    for c in sorted(concepts_dir.glob("*.md")):
      if c.stem == "index":
        continue
      if c.stem not in referenced_concepts:
        warnings.append(f"[orphan concept] concepts/{c.name} is not linked from any paper")

  print(f"Checked {len(md_files)} markdown notes in {content_dir}")
  for w in warnings:
    print(f"  WARN: {w}")
  for e in errors:
    print(f"  ERR : {e}")

  if errors:
    sys.exit(1)
  print("OK: Zero broken links or missing images.")


if __name__ == "__main__":
  main()
