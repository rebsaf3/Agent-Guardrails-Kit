"""Offline checks for this kit's schemas, examples, and Markdown artifacts."""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
IGNORED = {".git", ".venv", "__pycache__", ".pytest_cache", "node_modules"}
MARKDOWN = MarkdownIt("commonmark").enable("table")


def repository_files(root: Path, suffix: str) -> list[Path]:
    return sorted(
        path for path in root.rglob(f"*{suffix}")
        if path.is_file() and not any(part in IGNORED for part in path.relative_to(root).parts)
    )


def load_json(path: Path) -> object:
    """Reject duplicate keys as well as malformed or nonstandard JSON."""
    def unique_object(pairs: list[tuple[str, object]]) -> dict:
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate key: {key}")
            result[key] = value
        return result

    def invalid_constant(value: str) -> None:
        raise ValueError(f"nonstandard JSON constant: {value}")

    return json.loads(
        path.read_text(encoding="utf-8"),
        object_pairs_hook=unique_object,
        parse_constant=invalid_constant,
    )


def remote_refs(value: object) -> list[str]:
    refs = []
    if isinstance(value, dict):
        for key, item in value.items():
            if key == "$ref" and isinstance(item, str) and not item.startswith("#"):
                refs.append(item)
            else:
                refs.extend(remote_refs(item))
    elif isinstance(value, list):
        for item in value:
            refs.extend(remote_refs(item))
    return refs


def heading_anchors(text: str) -> set[str]:
    """Generate GitHub-style anchors for the plain headings used by this kit."""
    anchors = set()
    counts = {}
    tokens = MARKDOWN.parse(text)
    for index, token in enumerate(tokens):
        if token.type != "heading_open":
            continue
        inline = tokens[index + 1]
        label = "".join(
            child.content for child in inline.children or []
            if child.type in {"text", "code_inline"}
        )
        slug = re.sub(r"[^\w\- ]", "", label.lower()).replace(" ", "-")
        number = counts.get(slug, 0)
        counts[slug] = number + 1
        candidate = slug if number == 0 else f"{slug}-{number}"
        while candidate in anchors:
            number += 1
            counts[slug] = number + 1
            candidate = f"{slug}-{number}"
        anchors.add(candidate)
    return anchors


def exact_case_exists(root: Path, target: Path) -> bool:
    """Catch links that work on Windows but break on case-sensitive hosts."""
    current = root
    for part in target.relative_to(root).parts:
        if not current.is_dir() or part not in {child.name for child in current.iterdir()}:
            return False
        current /= part
    return True


def local_link_error(root: Path, source: Path, destination: str) -> str | None:
    parsed = urlsplit(destination)
    if parsed.scheme or parsed.netloc:
        return None  # External links are intentionally not fetched by offline checks.
    # resolve() canonicalizes casing on Windows. Preserve the requested spelling
    # for the portability check, then resolve separately for containment.
    requested = Path(os.path.abspath(source.parent / unquote(parsed.path))) if parsed.path else source
    target = requested.resolve()
    root = root.resolve()
    if not target.is_relative_to(root) or not requested.is_relative_to(root):
        return f"link escapes repository: {destination}"
    if not target.exists() or not exact_case_exists(root, requested):
        return f"missing or incorrectly cased local link: {destination}"
    if parsed.fragment and target.suffix.lower() == ".md":
        if unquote(parsed.fragment) not in heading_anchors(target.read_text(encoding="utf-8")):
            return f"missing heading anchor: {destination}"
    return None


def markdown_errors(root: Path, path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    tokens = MARKDOWN.parse(text)
    errors = []
    if not tokens or tokens[0].type != "heading_open" or tokens[0].tag != "h1":
        errors.append("document must start with a rendered H1 heading")
    if sum(token.type == "heading_open" and token.tag == "h1" for token in tokens) != 1:
        errors.append("document must contain exactly one H1 heading")
    lines = text.splitlines()
    for token in tokens:
        if token.type == "fence" and token.map:
            closing = lines[token.map[1] - 1]
            marker = re.escape(token.markup[0])
            if token.map[1] - token.map[0] < 2 or not re.fullmatch(
                rf" {{0,3}}{marker}{{{len(token.markup)},}}\s*", closing
            ):
                errors.append(f"unclosed code fence at line {token.map[0] + 1}")
        for child in token.children or []:
            destination = child.attrGet("href") if child.type == "link_open" else None
            if child.type == "image":
                destination = child.attrGet("src")
            if destination:
                error = local_link_error(root, path, destination)
                if error:
                    errors.append(error)
    if "{{" in text and ("examples" in path.relative_to(root).parts):
        errors.append("completed examples must not contain unresolved template fields")
    return errors


def check_repository(root: Path = ROOT) -> tuple[list[str], dict[str, int]]:
    root = root.resolve()
    errors = []
    if "date-time" not in FormatChecker.checkers:
        errors.append("date-time validation unavailable; install requirements-dev.txt")
    counts = {"schemas": 0, "examples": 0, "markdown": 0}
    validators = {}
    schema_dir = root / "templates" / "schemas"
    for path in repository_files(root, ".json"):
        relative = path.relative_to(root).as_posix()
        try:
            data = load_json(path)
        except (ValueError, OSError) as exc:
            errors.append(f"{relative}: {exc}")
            continue
        if path.parent != schema_dir:
            continue
        try:
            Draft202012Validator.check_schema(data)
            if data.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
                raise ValueError("expected Draft 2020-12 declaration")
            if remote_refs(data):
                raise ValueError("external $ref is not supported by offline repository checks")
            validators[path.name] = Draft202012Validator(data, format_checker=FormatChecker())
            counts["schemas"] += 1
        except (SchemaError, ValueError, AttributeError) as exc:
            errors.append(f"{relative}: invalid schema: {exc}")
    for required in ("Task_Envelope_Schema.json", "Run_Log_Schema.json"):
        if required not in validators:
            errors.append(f"missing valid required schema: {required}")
    example_dir = root / "examples"
    for path in repository_files(root, ".json"):
        if not path.is_relative_to(example_dir):
            continue
        relative = path.relative_to(root).as_posix()
        if path.name.startswith("Example_Task_Envelope"):
            schema_name = "Task_Envelope_Schema.json"
        elif path.name.startswith("Example_Run_Log"):
            schema_name = "Run_Log_Schema.json"
        else:
            errors.append(f"{relative}: register a schema mapping for this JSON example")
            continue
        if schema_name not in validators:
            continue
        try:
            data = load_json(path)
            failures = list(validators[schema_name].iter_errors(data))
            for failure in failures:
                location = ".".join(str(part) for part in failure.absolute_path) or "root"
                errors.append(f"{relative}: {location}: {failure.message}")
            counts["examples"] += 1
        except (ValueError, OSError) as exc:
            errors.append(f"{relative}: {exc}")
    if not counts["examples"]:
        errors.append("no JSON examples found")
    for path in repository_files(root, ".md"):
        relative = path.relative_to(root).as_posix()
        try:
            errors.extend(f"{relative}: {error}" for error in markdown_errors(root, path))
            counts["markdown"] += 1
        except (OSError, ValueError) as exc:
            errors.append(f"{relative}: {exc}")
    if not (root / "README.md").is_file():
        errors.append("missing README.md")
    return errors, counts


def main() -> int:
    errors, counts = check_repository()
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"FAILED: {len(errors)} artifact error(s).", file=sys.stderr)
        return 1
    print(
        f"PASS: {counts['schemas']} schemas, {counts['examples']} JSON examples, "
        f"{counts['markdown']} Markdown files. No external links or agent behavior evaluated."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
