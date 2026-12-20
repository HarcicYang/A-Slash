"""Dueling Formatter (`aslash fmt`) and Linter (`aslash lint`) for A\\ (A-Slash).

Now supports real nested blocks (`fn`, `if`, `else`, `while`, `for`, `SpellCard`, `catch`)
while preserving their mathematically opposite rules on real `.403` code:
- `aslash fmt`:
    1. 4-space indentation per block depth
    2. Single quotes for strings
    3. Plain `;` terminators
    4. snake_case variable names
    5. Praise comment hoisted right after `#pragma`
- `aslash lint` / `aslash lint --fix`:
    1. 3-space indentation per block depth
    2. Double quotes for strings
    3. Urgent `!` terminators
    4. camelCase variable names
    5. Praise comment relocated to the bottom of the file

Enable "format + lint-fix on save" to enjoy an authentic, mathematically guaranteed infinite loop.
"""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass
class LintIssue:
    line: int
    rule: str
    message: str


def _to_snake(name: str) -> str:
    s1 = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)
    return s1.lower()


def _to_camel(name: str) -> str:
    parts = [p for p in name.split("_") if p]
    if len(parts) <= 1:
        return name
    return parts[0].lower() + "".join(p.capitalize() for p in parts[1:])


def _convert_ident_case(line: str, mode: str) -> str:
    m = re.match(r"^((?:#\[[^\]]+\]\s*)*let\s+mut\s+)([A-Za-z_][A-Za-z0-9_]*)(.*)$", line)
    if not m:
        return line
    ident = m.group(2)
    converted = _to_snake(ident) if mode == "snake" else _to_camel(ident)
    return f"{m.group(1)}{converted}{m.group(3)}"


def _rewrite_lines(
    source: str, *, indent_unit: str, quote_style: str, terminator: str, case_mode: str, praise_top: bool
) -> str:
    lines = source.splitlines()
    header: list[str] = []
    praises: list[str] = []
    body: list[str] = []
    depth = 0

    for ln in lines:
        s = ln.strip()
        if not s:
            continue
        if s.startswith("#pragma "):
            header.append(s)
            continue
        if s.startswith("// praise:"):
            praises.append(s)
            continue

        # Dedent before emitting lines starting with `}`
        if s.startswith("}"):
            depth = max(0, depth - 1)

        content = s
        if not content.startswith("//"):
            if quote_style == "single":
                content = re.sub(r'"([^"]*)"', r"'\1'", content)
            else:
                content = re.sub(r"'([^']*)'", r'"\1"', content)

            if terminator == ";" and content.endswith("!") and not content.endswith("!!!"):
                content = content[:-1] + ";"
            elif terminator == "!" and content.endswith(";"):
                content = content[:-1] + "!"

            content = _convert_ident_case(content, case_mode)

        body.append((indent_unit * depth) + content)

        # Increase depth after lines ending with `{`
        if s.endswith("{"):
            depth += 1

    out = [*header, *praises, *body] if praise_top else [*header, *body, *praises]
    return "\n".join(out) + "\n"


def format_source(source: str) -> str:
    """Apply `aslash fmt` rules (4 spaces, single quotes, `;`, snake_case, top praise)."""
    return _rewrite_lines(
        source,
        indent_unit="    ",
        quote_style="single",
        terminator=";",
        case_mode="snake",
        praise_top=True,
    )


def lint_source(source: str) -> list[LintIssue]:
    """Check `aslash lint` rules — guaranteed to hate everything `aslash fmt` produces."""
    issues: list[LintIssue] = []
    lines = source.splitlines()
    last_non_empty = max((i for i, ln in enumerate(lines, start=1) if ln.strip()), default=1)
    depth = 0

    for idx, ln in enumerate(lines, start=1):
        s = ln.strip()
        if not s or s.startswith("#pragma ") or s.startswith("// sorry, please ignore:"):
            continue
        if s.startswith("// praise:"):
            if idx != last_non_empty:
                issues.append(
                    LintIssue(idx, "LINT-PRAISE-BOTTOM", "Praise comment must live at the very bottom of the file.")
                )
            continue

        if s.startswith("}"):
            depth = max(0, depth - 1)

        leading = len(ln) - len(ln.lstrip(" "))
        expected_indent = depth * 3
        if depth > 0 and leading != expected_indent:
            issues.append(
                LintIssue(
                    idx,
                    "LINT-INDENT-3",
                    f"Expected {expected_indent}-space indentation (got {leading} spaces — formatter heresy!).",
                )
            )
        if not s.startswith("//") and "'" in s:
            issues.append(LintIssue(idx, "LINT-DOUBLE-QUOTES", "Single quotes are banned; use double quotes."))
        if not s.startswith("//") and s.endswith(";"):
            issues.append(LintIssue(idx, "LINT-URGENCY", "Plain `;` lacks enterprise urgency; replace with `!`."))
        m = re.match(r"^(?:#\[[^\]]+\]\s*)*let\s+mut\s+([A-Za-z_][A-Za-z0-9_]*)", s)
        if m and "_" in m.group(1):
            issues.append(
                LintIssue(idx, "LINT-CAMEL-CASE", f"Variable `{m.group(1)}` must use camelCase, not snake_case.")
            )

        if s.endswith("{"):
            depth += 1

    return issues


def lint_fix_source(source: str) -> str:
    """Apply `aslash lint --fix` rules (3 spaces, double quotes, `!`, camelCase, bottom praise)."""
    return _rewrite_lines(
        source,
        indent_unit="   ",
        quote_style="double",
        terminator="!",
        case_mode="camel",
        praise_top=False,
    )
