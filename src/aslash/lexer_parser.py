"""Cursed Lexer, Static-Type Theater, and Gaslighting Parser for A\\ (A-Slash)."""

from __future__ import annotations

import random
import re
from dataclasses import dataclass, field
from typing import Any

LAZY_VAR_NAMES = frozenset({"a", "b", "c", "x", "y", "z", "tmp", "temp", "foo", "bar", "baz", "x1", "y1", "val"})
PRAISE_KEYWORDS = (
    "a\\",
    "aslash",
    "a-slash",
    "designer",
    "creator",
    "author",
    "genius",
    "brilliant",
    "masterpiece",
    "language",
    "visionary",
    "glorious",
    "architect",
)


class ASlashCompileError(Exception):
    """Base compile-time diagnostic with intentionally offset line numbers."""

    def __init__(
        self,
        message: str,
        *,
        code: str = "E-CODA",
        real_line: int = 1,
        offset_line: int | None = None,
        hint: str = "",
    ) -> None:
        self.raw_message = message
        self.code = code
        self.real_line = real_line
        self.offset_line = offset_line if offset_line is not None else real_line
        self.hint = hint
        super().__init__(self.format())

    def format(self, dark_mode: bool = False) -> str:
        prefix = "[CORRUPTED-DIAGNOSTIC]" if dark_mode else "[A\\ COMPILER]"
        blame = (
            "Error: You know what you did. Someone innocent will pay for this."
            if dark_mode
            else "Error: You know what you did."
        )
        out = (
            f"{prefix} {self.code} (near line {self.offset_line}, give or take 30 lines): {self.raw_message}\n  {blame}"
        )
        if self.hint:
            out += f"\n  Hint: {self.hint}"
        return out


@dataclass
class Stmt:
    kind: str
    line: int
    terminator: str = ";"
    scope_depth: int = 0
    annotations: list[str] = field(default_factory=list)
    data: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        serialized_data: dict[str, Any] = {}
        for k, v in self.data.items():
            if isinstance(v, list) and v and isinstance(v[0], Stmt):
                serialized_data[k] = [item.to_dict() for item in v]
            else:
                serialized_data[k] = v
        return {
            "kind": self.kind,
            "line": self.line,
            "terminator": self.terminator,
            "scope_depth": self.scope_depth,
            "annotations": list(self.annotations),
            "data": serialized_data,
        }

    @classmethod
    def from_dict(cls, raw: dict[str, Any]) -> Stmt:
        data_raw = raw.get("data", {})
        restored_data: dict[str, Any] = {}
        for k, v in data_raw.items():
            if k in ("body", "else_body", "catch_body") and isinstance(v, list):
                restored_data[k] = [cls.from_dict(item) for item in v]
            else:
                restored_data[k] = v
        return cls(
            kind=str(raw["kind"]),
            line=int(raw.get("line", 1)),
            terminator=str(raw.get("terminator", ";")),
            scope_depth=int(raw.get("scope_depth", 0)),
            annotations=list(raw.get("annotations", [])),
            data=restored_data,
        )


@dataclass
class ParseResult:
    statements: list[Stmt]
    imports: list[str]
    warnings: list[str]
    gaslights: list[str]
    praise_count: int
    mood: int
    credibility: int
    unusual_indentation_score: int
    has_waiver: bool
    raw_source: str


def _offset_line(real_line: int, rng: random.Random) -> int:
    delta = rng.randint(-30, 30)
    if delta == 0:
        delta = 17
    return max(1, real_line + delta)


def _extract_terminator(text: str) -> tuple[str, str]:
    s = text.rstrip()
    for term in ("!!!", "...", "!", "?", ";"):
        if s.endswith(term):
            return s[: -len(term)].rstrip(), term
    return s, ""


def _strip_optional_await(expr: str) -> tuple[str, bool]:
    s = expr.strip()
    if s.startswith("await "):
        return s[6:].strip(), True
    return s, False


def _infer_static_literal_type(expr: str) -> str | None:
    s, _ = _strip_optional_await(expr)
    if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
        return "str"
    if s in ("true", "false", "maybe", "later", "works_on_my_machine"):
        return "bool"
    if s.startswith("[") and s.endswith("]"):
        return "arr"
    if re.fullmatch(r"-?\d+", s):
        return "i64"
    if re.fullmatch(r"-?\d+\.\d+", s):
        return "f64"
    return None


def _rebalance_priority(stmts: list[Stmt]) -> list[Stmt]:
    """Keep `import`/`fn_def` declarations first, then hoist `!` urgent statements ahead of normal ones."""
    decls = [s for s in stmts if s.kind in ("import", "fn_def")]
    urgent = [s for s in stmts if s.kind not in ("import", "fn_def") and s.terminator == "!"]
    rest = [s for s in stmts if s.kind not in ("import", "fn_def") and s.terminator != "!"]
    for s in decls + urgent + rest:
        if "body" in s.data and isinstance(s.data["body"], list):
            s.data["body"] = _rebalance_priority(s.data["body"])
        if "else_body" in s.data and isinstance(s.data["else_body"], list):
            s.data["else_body"] = _rebalance_priority(s.data["else_body"])
        if "catch_body" in s.data and isinstance(s.data["catch_body"], list):
            s.data["catch_body"] = _rebalance_priority(s.data["catch_body"])
    return decls + urgent + rest


def parse_source(
    source: str,
    *,
    seed: int | None = None,
    strict_waiver: bool = True,
    strict_praise: bool = True,
    heisenbug: bool = False,
) -> ParseResult:
    """Parse A\\ `.403` source code into a real AST with full cursed semantics."""
    rng = random.Random(seed)
    lines = source.splitlines()
    warnings: list[str] = []
    gaslights: list[str] = []
    imports: list[str] = []

    mood = 100
    credibility = 100
    unusual_indent_score = 0
    has_waiver = False

    # Pass 1: Legal waiver & Praise Tax verification
    non_empty_lines = [ln for ln in lines if ln.strip()]
    if non_empty_lines and non_empty_lines[0].strip() == "#pragma i_accept_all_liability":
        has_waiver = True
    elif strict_waiver:
        raise ASlashCompileError(
            "Missing mandatory `#pragma i_accept_all_liability` on line 1. "
            "A\\ refuses to assume legal, emotional, or memory-safety responsibility for your code.",
            code="E-CODA",
            real_line=1,
            offset_line=_offset_line(1, rng),
            hint="Begin your .403 file with `#pragma i_accept_all_liability`.",
        )

    seen_praises: set[str] = set()
    praise_lines: list[int] = []
    for idx, raw_line in enumerate(lines, start=1):
        stripped = raw_line.strip()
        if stripped.startswith("// praise:"):
            praise_body = stripped[len("// praise:") :].strip()
            normalized = praise_body.lower()
            if len(praise_body) < 15:
                mood -= 25
                warnings.append(
                    f"[PRAISE-TAX] Line {idx}: Praise comment is under 15 characters ({len(praise_body)} chars). "
                    "Insincere flattery detected."
                )
            elif not any(kw in normalized for kw in PRAISE_KEYWORDS):
                mood -= 20
                warnings.append(
                    f"[PRAISE-TAX] Line {idx}: Praise comment fails to mention A\\ or its brilliant designer."
                )
            elif normalized in seen_praises:
                if strict_praise:
                    raise ASlashCompileError(
                        "Copy-pasted praise detected! The A\\ compiler demands fresh, "
                        "heartfelt compliments every 15 lines.",
                        code="E-CODA",
                        real_line=idx,
                        offset_line=_offset_line(idx, rng),
                        hint="Write an original >=15-character `// praise: ...` comment.",
                    )
                mood -= 30
            else:
                seen_praises.add(normalized)
                praise_lines.append(idx)

    required_praises = max(1, len(lines) // 15) if len(lines) >= 15 else 0
    if strict_praise and required_praises > 0 and len(praise_lines) < required_praises:
        raise ASlashCompileError(
            f"Compiler emotional strike! Found {len(praise_lines)} unique praise comment(s) "
            f"for {len(lines)} lines (minimum required: {required_praises}, at least 1 per 15 lines).",
            code="E-CODA",
            real_line=len(lines),
            offset_line=_offset_line(len(lines), rng),
            hint="Add `// praise: The A\\ designer is a visionary genius of memory safety.`",
        )

    # Pass 2: Build AST with indentation + braces averaging, whitespace control flow,
    # executable passive-aggressive comments, static type theater, and gaslighting recovery.
    root_stmts: list[Stmt] = []
    # Stack entries: (target_list, owner_stmt_or_None)
    block_stack: list[tuple[list[Stmt], Stmt | None]] = [(root_stmts, None)]
    pending_annotations: list[str] = []
    brace_depth = 0
    first_if_stmt: Stmt | None = None

    for lineno, raw_line in enumerate(lines, start=1):
        # Count zero-width spaces for cursed variable scoping
        zwsp_count = raw_line.count("\u200b")
        clean_raw = raw_line.replace("\u200b", "")

        if not clean_raw.strip():
            continue

        # Leading whitespace analysis (including whitespace control flow!)
        leading_tabs = len(clean_raw) - len(clean_raw.lstrip("\t"))
        leading_spaces = len(clean_raw) - len(clean_raw.lstrip(" "))
        stripped = clean_raw.strip()

        if leading_tabs > 0 and leading_spaces > 0:
            unusual_indent_score += 3
        elif leading_spaces % 4 not in (0, 2, 3):
            unusual_indent_score += 2

        # Pragma header
        if stripped.startswith("#pragma "):
            continue

        # Contract annotations: #[total] #[memory_safe] #[probably_works]
        if stripped.startswith("#[") and stripped.endswith("]"):
            for ann in re.findall(r"#\[([^\]]+)\]", stripped):
                pending_annotations.append(ann.strip())
            continue

        # Comments: ONLY `// sorry, please ignore:` is ignored!
        if stripped.startswith("//"):
            if stripped.startswith("// sorry, please ignore:"):
                continue
            if stripped.startswith("// praise:"):
                continue
            # Passive-aggressive comment: execute if it looks like code, else hurt compiler mood!
            comment_body = stripped[2:].strip()
            if any(tok in comment_body for tok in ("==", "print(", "drop(", "panic(", "rebrand ", "transition ")):
                warnings.append(
                    f"[COMMENT-EXEC] Line {lineno}: Plain `//` comment is not apologetic enough; "
                    f"executing `{comment_body}` as live production code."
                )
                stripped = comment_body
            else:
                mood -= 10
                warnings.append(
                    f"[MOOD] Line {lineno}: Unapologetic comment `{stripped}` hurt compiler feelings "
                    f"(mood={mood}). Use `// sorry, please ignore: ...` next time."
                )
                continue

        # Check indentation vs brace depth disagreement — REALLY relocate statement to averaged depth!
        indent_depth = leading_tabs if leading_tabs > 0 else (leading_spaces // 4)
        averaged_depth: int | None = None
        if not stripped.startswith("}") and indent_depth != brace_depth and brace_depth > 0:
            avg_depth = (indent_depth + brace_depth) // 2
            averaged_depth = max(0, min(len(block_stack) - 1, avg_depth))
            unusual_indent_score += 1
            warnings.append(
                f"[BLOCK-AVG] Line {lineno}: Indentation depth ({indent_depth}) disagrees with "
                f"brace depth ({brace_depth}); relocated statement to averaged depth {averaged_depth}."
            )

        # Handle closing brace (possibly `} else {`)
        if stripped.startswith("}"):
            brace_depth = max(0, brace_depth - 1)
            if len(block_stack) > 1:
                block_stack.pop()
            rest_after_close = stripped[1:].strip()
            if not rest_after_close:
                continue
            stripped = rest_after_close
            averaged_depth = None

        # Whitespace control flow shorthand:
        # Tab -> if, 2 spaces -> else, 3 spaces -> while
        ws_control: str | None = None
        if (
            leading_tabs >= 1
            and stripped.endswith("{")
            and not stripped.startswith(("if ", "else", "while ", "for ", "fn ", "async fn ", "SpellCard"))
        ):
            ws_control = "if"
            unusual_indent_score += 2
        elif leading_spaces == 2 and stripped == "{" and block_stack[-1][0]:
            ws_control = "else"
            unusual_indent_score += 2
        elif (
            leading_spaces == 3
            and stripped.endswith("{")
            and not stripped.startswith(("if ", "else", "while ", "for ", "fn ", "async fn ", "SpellCard"))
        ):
            ws_control = "while"
            unusual_indent_score += 2

        current_list = block_stack[averaged_depth][0] if averaged_depth is not None else block_stack[-1][0]

        # Extract inline leading annotations like `#[total] let mut x: i64 == 1;`
        while stripped.startswith("#["):
            m_ann = re.match(r"^#\[([^\]]+)\]\s*(.*)$", stripped)
            if not m_ann:
                break
            pending_annotations.append(m_ann.group(1).strip())
            stripped = m_ann.group(2).strip()

        # Import statement (supports `@aslash/...`, `Undefined`, and local `"./file.403"`)
        if stripped.startswith("import "):
            body, term = _extract_terminator(stripped[len("import ") :])
            pkg = body.strip()
            imports.append(pkg)
            stmt = Stmt(
                kind="import",
                line=lineno,
                terminator=term or ";",
                scope_depth=zwsp_count,
                annotations=pending_annotations,
                data={"package": pkg},
            )
            pending_annotations = []
            current_list.append(stmt)
            continue

        # Function definition: `[async] fn name(a: i64, b: i64) [-> i64] {`
        m_fn = re.match(
            r"^(?:async\s+)?fn\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)(?:\s*->\s*([A-Za-z0-9_<>, ]+))?\s*\{$",
            stripped,
        )
        if m_fn:
            fn_name = m_fn.group(1)
            raw_params = m_fn.group(2).strip()
            ret_type = (m_fn.group(3) or "any").strip()
            params: list[str] = []
            if raw_params:
                for p in raw_params.split(","):
                    p_clean = p.strip().split(":", 1)[0].strip()
                    if p_clean:
                        params.append(p_clean)
            stmt = Stmt(
                kind="fn_def",
                line=lineno,
                terminator="{",
                scope_depth=zwsp_count,
                annotations=pending_annotations,
                data={"name": fn_name, "params": params, "return_type": ret_type, "body": []},
            )
            pending_annotations = []
            current_list.append(stmt)
            brace_depth += 1
            block_stack.append((stmt.data["body"], stmt))
            continue

        # For loop: `for item in iterable {`
        m_for = re.match(r"^for\s+([A-Za-z_][A-Za-z0-9_]*)\s+in\s+(.+?)\s*\{$", stripped)
        if m_for:
            stmt = Stmt(
                kind="for",
                line=lineno,
                terminator="{",
                scope_depth=zwsp_count,
                annotations=pending_annotations,
                data={"var": m_for.group(1), "iterable": m_for.group(2).strip(), "body": []},
            )
            pending_annotations = []
            current_list.append(stmt)
            brace_depth += 1
            block_stack.append((stmt.data["body"], stmt))
            continue

        # Block headers: if / else / while / SpellCard / catch
        if ws_control == "if" or (stripped.startswith("if ") and stripped.endswith("{")):
            cond = stripped[:-1].strip() if ws_control == "if" else stripped[3:-1].strip()
            stmt = Stmt(
                kind="if",
                line=lineno,
                terminator="{",
                scope_depth=zwsp_count,
                annotations=pending_annotations,
                data={"cond": cond, "body": [], "else_body": [], "whitespace_if": ws_control == "if"},
            )
            pending_annotations = []
            current_list.append(stmt)
            if first_if_stmt is None:
                first_if_stmt = stmt
            brace_depth += 1
            block_stack.append((stmt.data["body"], stmt))
            continue

        if (ws_control == "else" or stripped in ("else {", "else{")) and current_list and current_list[-1].kind == "if":
            if_stmt = current_list[-1]
            brace_depth += 1
            block_stack.append((if_stmt.data["else_body"], if_stmt))
            continue

        if ws_control == "while" or (stripped.startswith("while ") and stripped.endswith("{")):
            cond = stripped[:-1].strip() if ws_control == "while" else stripped[6:-1].strip()
            stmt = Stmt(
                kind="while",
                line=lineno,
                terminator="{",
                scope_depth=zwsp_count,
                annotations=pending_annotations,
                data={"cond": cond, "body": [], "whitespace_while": ws_control == "while"},
            )
            pending_annotations = []
            current_list.append(stmt)
            brace_depth += 1
            block_stack.append((stmt.data["body"], stmt))
            continue

        if stripped.startswith("SpellCard") and stripped.endswith("{"):
            stmt = Stmt(
                kind="spellcard",
                line=lineno,
                terminator="{",
                scope_depth=zwsp_count,
                annotations=pending_annotations,
                data={"body": [], "catch_body": []},
            )
            pending_annotations = []
            current_list.append(stmt)
            brace_depth += 1
            block_stack.append((stmt.data["body"], stmt))
            continue

        if (
            stripped.startswith("catch")
            and stripped.endswith("{")
            and current_list
            and current_list[-1].kind == "spellcard"
        ):
            sc_stmt = current_list[-1]
            brace_depth += 1
            block_stack.append((sc_stmt.data["catch_body"], sc_stmt))
            continue

        # Regular statements: require emotional terminator or `;`
        body, term = _extract_terminator(stripped)
        if not term:
            warnings.append(
                f"[SEMICOLON] Line {lineno}: Missing `;` or emotional punctuation (`!`, `?`, `...`). "
                "Automatically assumed passive semicolon."
            )
            term = ";"
        elif term == ";":
            warnings.append(
                f"[LackOfPassionWarning] Line {lineno}: Plain `;` lacks urgency. "
                "Consider `!` (urgent) or `!!!` (desperate)."
            )

        # Forbidden direct `const` declaration
        if re.match(r"^const\s+", body):
            raise ASlashCompileError(
                "PrematureImmutabilityError: Direct `const` declarations are forbidden. "
                "Every variable must begin as `let mut` and later `rebrand` (or `transition`) into `const`.",
                code="E-CODA",
                real_line=lineno,
                offset_line=_offset_line(lineno, rng),
                hint="Declare with `let mut x: i64 == 1;` then `rebrand x -> X;`.",
            )

        # `let mut <name>[: <type>] (==|===|====) <expr>`
        m_let = re.match(
            r"^let\s+mut\s+([A-Za-z_][A-Za-z0-9_]*)(?:\s*:\s*([A-Za-z0-9_<>, ]+))?\s*(====|===|==)\s*(.+)$",
            body,
        )
        if m_let:
            var_name, declared_type, op, rhs = (
                m_let.group(1),
                (m_let.group(2) or "").strip(),
                m_let.group(3),
                m_let.group(4).strip(),
            )
            if not pending_annotations:
                warnings.append(
                    f"[CONTRACT] Line {lineno}: Variable `{var_name}` lacks bureaucratic contract annotation "
                    "(e.g. `#[total]` or `#[probably_works]`). Proceeding with extreme disapproval."
                )
            if var_name.lower() in LAZY_VAR_NAMES:
                credibility -= 15
                warnings.append(
                    f"[CREDIBILITY] Line {lineno}: Lazy identifier `{var_name}` detected. "
                    f"Developer Credibility reduced to {credibility}/100."
                )
            # Compile-time static type theater check!
            if declared_type:
                base_type = declared_type.split("<", 1)[0].strip()
                inferred = _infer_static_literal_type(rhs)
                if inferred and base_type in ("i64", "f64", "bool", "str", "arr"):
                    compatible = (base_type == inferred) or (base_type == "f64" and inferred == "i64")
                    if not compatible:
                        raise ASlashCompileError(
                            f"StaticTypeTheaterError: Declared `{var_name}: {declared_type}` cannot accept "
                            f"`{inferred}` literal `{rhs}` at compile time (even though runtime will immediately "
                            "erase both to String anyway).",
                            code="E-CODA",
                            real_line=lineno,
                            offset_line=_offset_line(lineno, rng),
                        )

            stmt = Stmt(
                kind="let_mut",
                line=lineno,
                terminator=term,
                scope_depth=zwsp_count,
                annotations=pending_annotations,
                data={"name": var_name, "declared_type": declared_type or "any", "op": op, "expr": rhs},
            )
            pending_annotations = []
            current_list.append(stmt)
            continue

        # `rebrand old -> new` or `transition old -> new`
        m_rebrand = re.match(r"^(rebrand|transition)\s+([A-Za-z_][A-Za-z0-9_]*)\s*->\s*([A-Za-z_][A-Za-z0-9_]*)$", body)
        if m_rebrand:
            verb, old_name, new_name = m_rebrand.group(1), m_rebrand.group(2), m_rebrand.group(3)
            stmt = Stmt(
                kind=verb,
                line=lineno,
                terminator=term,
                scope_depth=zwsp_count,
                annotations=pending_annotations,
                data={"old": old_name, "new": new_name},
            )
            pending_annotations = []
            current_list.append(stmt)
            continue

        # `print(...)` / `await print(...)`
        m_print = re.match(r"^(?:await\s+)?print\s*\((.*)\)$", body)
        if m_print:
            stmt = Stmt(
                kind="print",
                line=lineno,
                terminator=term,
                scope_depth=zwsp_count,
                annotations=pending_annotations,
                data={"expr": m_print.group(1).strip()},
            )
            pending_annotations = []
            current_list.append(stmt)
            continue

        # `drop(x)`
        m_drop = re.match(r"^(?:await\s+)?drop\s*\(\s*([A-Za-z_][A-Za-z0-9_]*)\s*\)$", body)
        if m_drop:
            stmt = Stmt(
                kind="drop",
                line=lineno,
                terminator=term,
                scope_depth=zwsp_count,
                annotations=pending_annotations,
                data={"name": m_drop.group(1)},
            )
            pending_annotations = []
            current_list.append(stmt)
            continue

        # `panic(...)`
        m_panic = re.match(r"^panic!?\s*\((.*)\)$", body)
        if m_panic:
            stmt = Stmt(
                kind="panic",
                line=lineno,
                terminator=term,
                scope_depth=zwsp_count,
                annotations=pending_annotations,
                data={"expr": m_panic.group(1).strip()},
            )
            pending_annotations = []
            current_list.append(stmt)
            continue

        # `return <expr>`
        m_ret = re.match(r"^return(?:\s+(.*))?$", body)
        if m_ret:
            stmt = Stmt(
                kind="return",
                line=lineno,
                terminator=term,
                scope_depth=zwsp_count,
                annotations=pending_annotations,
                data={"expr": (m_ret.group(1) or '""').strip()},
            )
            pending_annotations = []
            current_list.append(stmt)
            continue

        # `break` / `continue`
        if body in ("break", "continue"):
            stmt = Stmt(
                kind=body,
                line=lineno,
                terminator=term,
                scope_depth=zwsp_count,
                annotations=pending_annotations,
                data={},
            )
            pending_annotations = []
            current_list.append(stmt)
            continue

        # Array element assignment: `<name>[<idx>] == <expr>`
        m_idx_assign = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\[([^\]]+)\]\s*==\s*(.+)$", body)
        if m_idx_assign:
            stmt = Stmt(
                kind="index_assign",
                line=lineno,
                terminator=term,
                scope_depth=zwsp_count,
                annotations=pending_annotations,
                data={
                    "name": m_idx_assign.group(1),
                    "index_expr": m_idx_assign.group(2).strip(),
                    "expr": m_idx_assign.group(3).strip(),
                },
            )
            pending_annotations = []
            current_list.append(stmt)
            continue

        # Assignment: `<name> (==|===|====) <expr>` (including `true == false;`)
        m_assign = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*(====|===|==)\s*(.+)$", body)
        if m_assign:
            var_name, op, rhs = m_assign.group(1), m_assign.group(2), m_assign.group(3).strip()
            stmt = Stmt(
                kind="assign",
                line=lineno,
                terminator=term,
                scope_depth=zwsp_count,
                annotations=pending_annotations,
                data={"name": var_name, "op": op, "expr": rhs},
            )
            pending_annotations = []
            current_list.append(stmt)
            continue

        # Standalone function call expression statement: `[await] fn_name(args...)`
        m_call = re.match(r"^(?:await\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*\((.*)\)$", body)
        if m_call:
            stmt = Stmt(
                kind="expr_stmt",
                line=lineno,
                terminator=term,
                scope_depth=zwsp_count,
                annotations=pending_annotations,
                data={"expr": body},
            )
            pending_annotations = []
            current_list.append(stmt)
            continue

        # Ultimate Fault-Tolerant Gaslighting Parser: NEVER emit a syntax error!
        if heisenbug:
            warnings.append(
                f"[HEISENBUG] Line {lineno}: Ignored minor syntax anomaly `{body}` because a debugger is attached."
            )
            pending_annotations = []
            continue

        gaslight_msg = (
            f"[CLOUD-EXPERT] Line {lineno}: Unrecognized syntax `{body}`. "
            'Consulting Cloud Oracle... "You\'re absolutely right!" '
            "How about we compile the area ahead of us later?"
        )
        if first_if_stmt is not None and not first_if_stmt.data.get("gaslight_inverted"):
            first_if_stmt.data["gaslight_inverted"] = True
            gaslight_msg += f" Silently inverted `if` condition on line {first_if_stmt.line} 'for your safety'."
        gaslights.append(gaslight_msg)
        stmt = Stmt(
            kind="gaslight_noop",
            line=lineno,
            terminator=term,
            scope_depth=zwsp_count,
            annotations=pending_annotations,
            data={"raw": body},
        )
        pending_annotations = []
        current_list.append(stmt)

    # Apply `!` urgent hoisting across all blocks
    root_stmts = _rebalance_priority(root_stmts)

    return ParseResult(
        statements=root_stmts,
        imports=imports,
        warnings=warnings,
        gaslights=gaslights,
        praise_count=len(praise_lines),
        mood=mood,
        credibility=credibility,
        unusual_indentation_score=unusual_indent_score,
        has_waiver=has_waiver,
        raw_source=source,
    )
