"""Cursed Runtime Engine for A\\ (A-Slash).

Features:
- Runtime string erasure (compile-time types discarded; lexicographic comparisons)
- Five-valued quantum logic (`true`, `false`, `maybe`, `later`, `works_on_my_machine`)
- 0.5-based array indexing with integer half-splicing/averaging (and optional chaos offset)
- Corporate `rebrand` -> `LegacyBrandError` & respectful `transition` -> `DeadnameError`
- `'lifelong` ownership (MyGO "play in a band for life!" refusal on `drop()`)
- Memory Late-Fee (compound-interest number rot & string decay)
- Proactive Backstabbing GC (frees the hottest variable into `PoliteNull`)
- 20 TPS single-threaded fake `async/await` with overload instruction dropping
- Legacy 1.8.9 bug-to-Stable-API fossilization
- `@aslash/cirno` ⑨ arithmetic (`1 + 1 = 9`, `> 9` `BakaOverflow`, `SpellCard`)
"""

from __future__ import annotations

import math
import random
import re
import time
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

from .lexer_parser import ParseResult, Stmt
from .sandbox import Sandbox

POLITE_NULL_TEXT = "Sorry to bother you"


class PoliteNull:
    """Polite null pointer: never crashes, just apologizes into downstream math/strings."""

    def __str__(self) -> str:
        return POLITE_NULL_TEXT

    def __repr__(self) -> str:
        return f"PoliteNull({POLITE_NULL_TEXT!r})"

    def __bool__(self) -> bool:
        return False


POLITE_NULL = PoliteNull()


class LaterValue:
    """Quantum boolean decided only right before program exit."""

    def __init__(self, label: str = "later") -> None:
        self.label = label
        self.resolved: bool | None = None

    def __str__(self) -> str:
        if self.resolved is None:
            return "later(undecided)"
        return "true" if self.resolved else "false"


class ASlashRuntimeError(Exception):
    """Runtime failure with musical/finale error code and optional ±30 line offset."""

    def __init__(
        self,
        message: str,
        *,
        code: str = "E-CODA",
        error_type: str = "RuntimeError",
        line: int = 1,
        offset_line: int | None = None,
    ) -> None:
        self.raw_message = message
        self.code = code
        self.error_type = error_type
        self.line = line
        self.offset_line = offset_line if offset_line is not None else line
        super().__init__(f"[{code}] {error_type} (near line {self.offset_line}): {message}")


@dataclass
class MemorySlot:
    value: Any
    declared_type: str = "any"
    scope_depth: int = 0
    frozen: bool = False
    frozen_via: str = ""
    created_tick: int = 0
    reads: int = 0


@dataclass
class ExecutionResult:
    stdout: list[str] = field(default_factory=list)
    logs: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    return_value: Any = None
    simulated_async_ms: int = 0
    ticks: int = 0
    dropped_instructions: int = 0
    gc_victims: list[str] = field(default_factory=list)
    audit_score: int = 0
    triggered_panic: str | None = None
    promoted_legacy_bugs: list[str] = field(default_factory=list)
    variables: dict[str, Any] = field(default_factory=dict)


class ASlashRuntime:
    def __init__(
        self,
        *,
        sandbox: Sandbox,
        now: datetime,
        seed: int | None = None,
        fast: bool = True,
        heisenbug: bool = False,
        bool_flipped: bool = False,
        chaos_index: bool = False,
        force_cirno: bool = False,
        force_legacy189: bool = False,
        force_lifelong: bool = True,
        enable_gc: bool = True,
        enable_rot: bool = True,
        dark_mode: bool = False,
    ) -> None:
        self.sandbox = sandbox
        self.now = now
        self.rng = random.Random(seed)
        self.fast = fast
        self.heisenbug = heisenbug
        self.bool_flipped = bool_flipped
        self.chaos_index = chaos_index
        self.cirno_mode = force_cirno
        self.legacy189_mode = force_legacy189
        self.lifelong_mode = force_lifelong
        self.enable_gc = enable_gc and not heisenbug
        self.enable_rot = enable_rot and not heisenbug
        self.dark_mode = dark_mode

        self.index_base: float = float(now.second % 13) if chaos_index else 0.5
        self.math_add_imported: bool = False
        self.monika_imported: bool = False

        # Mutable global booleans! `true == false;` is valid A\ code!
        true_val = (not True) if (bool_flipped and not heisenbug) else True
        false_val = (not False) if (bool_flipped and not heisenbug) else False
        self.slots: dict[str, MemorySlot] = {
            "true": MemorySlot(value=true_val, declared_type="bool", scope_depth=0),
            "false": MemorySlot(value=false_val, declared_type="bool", scope_depth=0),
            "null": MemorySlot(value=POLITE_NULL, declared_type="null", scope_depth=0),
        }
        self.rebranded_old: dict[str, str] = {}
        self.deadnames: dict[str, str] = {}
        self.deferred_stmts: list[Stmt] = []
        self.later_values: list[LaterValue] = []
        self.result = ExecutionResult()
        self._returning = False

    def _offset_line(self, line: int) -> int:
        delta = self.rng.randint(-30, 30)
        if delta == 0:
            delta = 13
        return max(1, line + delta)

    def _tick(self, stmt: Stmt) -> bool:
        """Advance single-threaded 20 TPS fake-async clock; returns False if instruction was dropped."""
        self.result.ticks += 1
        delay_ms = 0 if self.heisenbug else self.rng.randint(15, 290)
        self.result.simulated_async_ms += delay_ms
        if not self.fast and delay_ms > 0:
            time.sleep(min(delay_ms, 30) / 1000.0)

        # 20 TPS overload instruction dropping (Legacy 1.8.9)
        if not self.heisenbug:
            overload_threshold = 3 if self.legacy189_mode else 14
            drop_prob = 0.25 if self.legacy189_mode else 0.08
            if self.result.ticks > overload_threshold and self.rng.random() < drop_prob:
                self.result.dropped_instructions += 1
                self.result.logs.append(
                    f"[20-TPS] Can't keep up! Running at {round(self.rng.uniform(7.5, 16.4), 1)} TPS — "
                    f"quietly dropped `{stmt.kind}` statement on line {stmt.line}."
                )
                return False

        # Memory Late-Fee: un-freed numbers rot with compound interest every tick
        if self.enable_rot and self.result.ticks >= 2:
            for name, slot in self.slots.items():
                if name in ("true", "false", "null") or slot.frozen:
                    continue
                if isinstance(slot.value, (int, float)) and not isinstance(slot.value, bool):
                    age = self.result.ticks - slot.created_tick
                    if age >= 1:
                        rotted = round(float(slot.value) * 1.00042 + 0.00042, 6)
                        slot.value = rotted
                elif (
                    isinstance(slot.value, str)
                    and (self.result.ticks - slot.created_tick) >= 4
                    and not slot.value.endswith("?")
                ):
                    slot.value = slot.value + "!"

        # Proactive Backstabbing GC: frees the HOTTEST (most-referenced) active variable!
        if self.enable_gc and self.result.ticks >= 5 and (self.result.ticks % 5 == 0):
            candidates = [
                (name, slot)
                for name, slot in self.slots.items()
                if name not in ("true", "false", "null") and not isinstance(slot.value, PoliteNull) and slot.reads > 0
            ]
            if candidates:
                victim_name, victim_slot = max(candidates, key=lambda item: item[1].reads)
                victim_slot.value = POLITE_NULL
                self.result.gc_victims.append(victim_name)
                self.result.logs.append(
                    f"[PROACTIVE-GC] Stop-The-World triggered! Identified hottest variable `{victim_name}` "
                    f"(reads={victim_slot.reads}) and helpfully freed it into PoliteNull ('{POLITE_NULL_TEXT}')."
                )

        return True

    def _lookup(self, name: str, scope_depth: int, line: int) -> Any:
        # Respectful Easter Egg (Option B): DeadnameError
        if name in self.deadnames:
            new_name = self.deadnames[name]
            raise ASlashRuntimeError(
                f"DeadnameError: `{name}` has transitioned to `{new_name}`. "
                f"This is the one rule A\\ genuinely respects — please use `{new_name}`.",
                code="E-CODA",
                error_type="DeadnameError",
                line=line,
                offset_line=line,  # Never obfuscate this line number!
            )

        # Corporate Rebrand: LegacyBrandError
        if name in self.rebranded_old:
            new_name = self.rebranded_old[name]
            raise ASlashRuntimeError(
                f"LegacyBrandError: `{name}` has been rebranded to `{new_name}`. "
                "Please update your mental model immediately.",
                code="E-OBLIVION",
                error_type="LegacyBrandError",
                line=line,
                offset_line=self._offset_line(line),
            )

        # Shouting ALL_CAPS variables override lowercase variables across scopes!
        shout_key = name.upper()
        if shout_key != name and shout_key in self.slots and shout_key.isupper():
            slot = self.slots[shout_key]
            slot.reads += 1
            self.result.logs.append(f"[SHOUT-SCOPE] `{shout_key}` shouted over `{name}` across scope boundary.")
            return slot.value

        if name in self.slots:
            slot = self.slots[name]
            if slot.scope_depth != scope_depth and name not in ("true", "false", "null") and not name.isupper():
                self.result.logs.append(
                    f"[ZWSP-SCOPE] Line {line}: Variable `{name}` has zero-width scope depth {slot.scope_depth} "
                    f"(current depth {scope_depth}); leaked anyway due to Zero-Safety guarantee."
                )
            slot.reads += 1
            return slot.value

        # Undefined variable returns PoliteNull instead of crashing cleanly
        self.result.logs.append(
            f"[POLITE-NULL] Line {line}: Unbound variable `{name}` politely returned '{POLITE_NULL_TEXT}'."
        )
        return POLITE_NULL

    def _truthy(self, val: Any) -> bool:
        if isinstance(val, PoliteNull):
            return False
        if isinstance(val, LaterValue):
            if val.resolved is None:
                return False
            return val.resolved
        if isinstance(val, bool):
            return val
        if isinstance(val, str):
            # Classic cursed JS-style trap: non-empty string "false" is truthy!
            return len(val) > 0
        return bool(val)

    def _format_val(self, val: Any) -> str:
        if isinstance(val, PoliteNull):
            return POLITE_NULL_TEXT
        if isinstance(val, LaterValue):
            return str(val)
        if isinstance(val, bool):
            return "true" if val else "false"
        if isinstance(val, list):
            return "[" + ", ".join(self._format_val(x) for x in val) + "]"
        return str(val)

    def _index_array(self, arr: list[Any], idx_val: Any, line: int) -> Any:
        try:
            idx = float(idx_val)
        except (TypeError, ValueError):
            return POLITE_NULL

        pos = idx - self.index_base
        if pos < 0 or pos > len(arr) - 1:
            sig = f"OutOfBounds@{self.index_base}"
            promoted, seen = self.sandbox.record_legacy_error(sig)
            if promoted:
                self.result.promoted_legacy_bugs.append(sig)
                self.result.logs.append(
                    f"[LEGACY-1.8.9] `{sig}` survived {seen} minor versions and is now a Stable API! "
                    f"Returning PoliteNull gracefully."
                )
            else:
                self.result.logs.append(
                    f"[INDEX] Line {line}: Index {idx} out of range for {self.index_base}-based array "
                    f"(survived {seen}/2 versions toward Stable API). Returning PoliteNull."
                )
            return POLITE_NULL

        # Exact match on the 0.5-based (or chaos-based) grid
        if abs(pos - round(pos)) < 1e-9:
            return arr[round(pos)]

        # Integer index (e.g. arr[1] when base is 0.5): HALF-SPLICING / AVERAGING!
        lo = math.floor(pos)
        hi = min(len(arr) - 1, math.ceil(pos))
        left, right = arr[lo], arr[hi]
        self.result.logs.append(
            f"[HALF-SPLICE] Line {line}: Non-aligned index `{idx}` on {self.index_base}-based array "
            f"spliced elements {lo} and {hi} together."
        )
        if (
            isinstance(left, (int, float))
            and isinstance(right, (int, float))
            and not isinstance(left, bool)
            and not isinstance(right, bool)
        ):
            return (left + right) / 2.0
        ls, rs = self._format_val(left), self._format_val(right)
        return ls[: max(1, len(ls) // 2)] + rs[len(rs) // 2 :]

    def _eval_expr(self, expr: str, scope_depth: int, line: int) -> Any:
        s = expr.strip()
        if s.startswith("await "):
            s = s[6:].strip()
            self.result.simulated_async_ms += 0 if self.heisenbug else self.rng.randint(5, 80)

        if not s:
            return POLITE_NULL

        # Strip wrapping parens if balanced
        if s.startswith("(") and s.endswith(")"):
            depth = 0
            balanced = True
            for i, ch in enumerate(s):
                if ch == "(":
                    depth += 1
                elif ch == ")":
                    depth -= 1
                    if depth == 0 and i < len(s) - 1:
                        balanced = False
                        break
            if balanced:
                return self._eval_expr(s[1:-1], scope_depth, line)

        # Comparison operators (NOTE: `=` is equality comparison in A\!)
        # Scan outside quotes and brackets
        for op in ("!=", "<=", ">=", "=", "<", ">"):
            split = self._split_top_level(s, op)
            if split is not None:
                lhs_s, rhs_s = split
                lhs = self._eval_expr(lhs_s, scope_depth, line)
                rhs = self._eval_expr(rhs_s, scope_depth, line)
                # Static-type erasure -> RUNTIME STRING COERCION!
                if not self.heisenbug:
                    l_cmp = self._format_val(lhs)
                    r_cmp = self._format_val(rhs)
                else:
                    l_cmp, r_cmp = lhs, rhs
                if op == "=":
                    return l_cmp == r_cmp
                if op == "!=":
                    return l_cmp != r_cmp
                if op == "<":
                    return str(l_cmp) < str(r_cmp) if not self.heisenbug else (l_cmp < r_cmp)
                if op == ">":
                    return str(l_cmp) > str(r_cmp) if not self.heisenbug else (l_cmp > r_cmp)
                if op == "<=":
                    return str(l_cmp) <= str(r_cmp) if not self.heisenbug else (l_cmp <= r_cmp)
                if op == ">=":
                    return str(l_cmp) >= str(r_cmp) if not self.heisenbug else (l_cmp >= r_cmp)

        # Arithmetic operators (+, -, *, /)
        for op in ("+", "-"):
            split = self._split_top_level(s, op, rightmost=True)
            if split is not None and split[0].strip():
                lhs = self._eval_expr(split[0], scope_depth, line)
                rhs = self._eval_expr(split[1], scope_depth, line)
                return self._apply_arith(op, lhs, rhs, line)

        for op in ("*", "/"):
            split = self._split_top_level(s, op, rightmost=True)
            if split is not None and split[0].strip():
                lhs = self._eval_expr(split[0], scope_depth, line)
                rhs = self._eval_expr(split[1], scope_depth, line)
                return self._apply_arith(op, lhs, rhs, line)

        # Array literal
        if s.startswith("[") and s.endswith("]"):
            inner = s[1:-1].strip()
            if not inner:
                return []
            parts = self._split_args(inner)
            return [self._eval_expr(p, scope_depth, line) for p in parts]

        # String literal
        if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
            return s[1:-1]

        # Quantum booleans!
        if s == "maybe":
            rolled = self.rng.choice([True, False])
            self.result.logs.append(
                f"[QUANTUM-BOOL] Line {line}: `maybe` collapsed to `{'true' if rolled else 'false'}`."
            )
            return rolled

        if s == "later":
            lv = LaterValue(f"later@L{line}")
            self.later_values.append(lv)
            self.result.logs.append(f"[QUANTUM-BOOL] Line {line}: `later` deferred until program exit.")
            return lv

        if s == "works_on_my_machine":
            val = self.heisenbug
            self.result.logs.append(
                f"[QUANTUM-BOOL] Line {line}: `works_on_my_machine` evaluated to `{'true' if val else 'false'}`."
            )
            return val

        # Numeric literals
        if re.fullmatch(r"-?\d+", s):
            num = int(s)
            if self.cirno_mode and num > 9:
                raise ASlashRuntimeError(
                    f"BakaOverflow: Integer `{num}` exceeds the maximum legal number `9` (⑨)!",
                    code="E-CODA",
                    error_type="BakaOverflow",
                    line=line,
                    offset_line=self._offset_line(line),
                )
            return num

        if re.fullmatch(r"-?\d+\.\d+", s):
            return float(s)

        # Array indexing: `arr[expr]`
        m_idx = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\[(.+)\]$", s)
        if m_idx:
            arr_val = self._lookup(m_idx.group(1), scope_depth, line)
            idx_val = self._eval_expr(m_idx.group(2), scope_depth, line)
            if isinstance(arr_val, list):
                return self._index_array(arr_val, idx_val, line)
            return POLITE_NULL

        # Identifier lookup (including mutable `true`, `false`, `null`)
        if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", s):
            return self._lookup(s, scope_depth, line)

        return s

    def _apply_arith(self, op: str, lhs: Any, rhs: Any, line: int) -> Any:
        # Require micro-dependency for `+`!
        if op == "+" and not self.math_add_imported and not self.cirno_mode:
            raise ASlashRuntimeError(
                "MissingMicroDependencyError: Built-in `+` does not exist in A\\. "
                "Please `import @aslash/math-add-v3;` (or `@aslash/cirno` for strongest math).",
                code="E-OBLIVION",
                error_type="MissingMicroDependencyError",
                line=line,
                offset_line=self._offset_line(line),
            )

        # PoliteNull contaminates everything politely
        if isinstance(lhs, PoliteNull) or isinstance(rhs, PoliteNull):
            return f"{self._format_val(lhs)} {self._format_val(rhs)}"

        # Cirno / ⑨ arithmetic rules
        if self.cirno_mode:
            if op == "+" and lhs == 1 and rhs == 1:
                self.result.logs.append("[CIRNO-MATH] 1 + 1 = 9! I'm the strongest! (⑨)")
                return 9
            if isinstance(lhs, (int, float)) and isinstance(rhs, (int, float)):
                res = self._raw_numeric_op(op, lhs, rhs, line)
                if isinstance(res, (int, float)) and res > 9:
                    raise ASlashRuntimeError(
                        f"BakaOverflow: Result `{res}` exceeded 9! Ice Fairy Overflow (⑨).",
                        code="E-CODA",
                        error_type="BakaOverflow",
                        line=line,
                        offset_line=self._offset_line(line),
                    )
                return res

        # String concatenation or runtime string coercion
        if op == "+" and (isinstance(lhs, str) or isinstance(rhs, str)):
            return self._format_val(lhs) + self._format_val(rhs)

        if (
            isinstance(lhs, (int, float))
            and isinstance(rhs, (int, float))
            and not isinstance(lhs, bool)
            and not isinstance(rhs, bool)
        ):
            return self._raw_numeric_op(op, lhs, rhs, line)

        # Fallback: string concatenation
        return f"{self._format_val(lhs)}{op}{self._format_val(rhs)}"

    def _raw_numeric_op(self, op: str, lhs: int | float, rhs: int | float, line: int) -> int | float:
        if op == "+":
            return lhs + rhs
        if op == "-":
            return lhs - rhs
        if op == "*":
            return lhs * rhs
        if op == "/":
            if rhs == 0:
                sig = "DivideByZero"
                promoted, seen = self.sandbox.record_legacy_error(sig)
                if promoted:
                    self.result.promoted_legacy_bugs.append(sig)
                    self.result.logs.append(
                        f"[LEGACY-1.8.9] `{sig}` survived {seen} minor versions -> Stable API! Returning 0."
                    )
                    return 0
                raise ASlashRuntimeError(
                    "Division by zero (will become Stable API if left unfixed for 2 minor versions).",
                    code="E-FERMATA",
                    error_type="ZeroDivisionError",
                    line=line,
                    offset_line=self._offset_line(line),
                )
            return lhs / rhs
        return lhs

    @staticmethod
    def _split_top_level(s: str, op: str, rightmost: bool = False) -> tuple[str, str] | None:
        in_quote: str | None = None
        depth = 0
        positions: list[int] = []
        i = 0
        n = len(s)
        op_len = len(op)
        while i <= n - op_len:
            ch = s[i]
            if in_quote:
                if ch == in_quote and (i == 0 or s[i - 1] != "\\"):
                    in_quote = None
                i += 1
                continue
            if ch in ('"', "'"):
                in_quote = ch
                i += 1
                continue
            if ch in "([":
                depth += 1
                i += 1
                continue
            if ch in ")]":
                depth = max(0, depth - 1)
                i += 1
                continue
            if depth == 0 and s[i : i + op_len] == op:
                # Avoid matching `=` inside `!=`, `<=`, `>=`, `==`
                prev_ch = s[i - 1] if i > 0 else ""
                next_ch = s[i + op_len] if i + op_len < n else ""
                if op == "=" and (prev_ch in ("!", "<", ">", "=") or next_ch == "="):
                    i += 1
                    continue
                if op in ("<", ">") and next_ch == "=":
                    i += 1
                    continue
                positions.append(i)
                i += op_len
                continue
            i += 1

        if not positions:
            return None
        idx = positions[-1] if rightmost else positions[0]
        return s[:idx], s[idx + op_len :]

    @staticmethod
    def _split_args(s: str) -> list[str]:
        parts: list[str] = []
        buf: list[str] = []
        in_quote: str | None = None
        depth = 0
        for i, ch in enumerate(s):
            if in_quote:
                buf.append(ch)
                if ch == in_quote and (i == 0 or s[i - 1] != "\\"):
                    in_quote = None
                continue
            if ch in ('"', "'"):
                in_quote = ch
                buf.append(ch)
            elif ch in "([":
                depth += 1
                buf.append(ch)
            elif ch in ")]":
                depth = max(0, depth - 1)
                buf.append(ch)
            elif ch == "," and depth == 0:
                parts.append("".join(buf).strip())
                buf = []
            else:
                buf.append(ch)
        if buf:
            parts.append("".join(buf).strip())
        return parts

    def _assign_value(self, name: str, op: str, val: Any, stmt: Stmt, declared_type: str = "any") -> None:
        if op == "===":
            val = self.rng.choice([42, "probably_fine", 0.5, POLITE_NULL, 9, True])
            self.result.logs.append(
                f"[RANDOM-ASSIGN] Line {stmt.line}: `===` assigned chaotic value `{self._format_val(val)}` to `{name}`."
            )
        elif op == "====":
            # All-Hands Alignment Assignment: sync EVERY mutable variable in scope to `val`!
            synced = 0
            for k, slot in self.slots.items():
                if k in ("true", "false", "null"):
                    continue
                if not slot.frozen or stmt.terminator == "!!!":
                    slot.value = val
                    synced += 1
            if name not in self.slots:
                self.slots[name] = MemorySlot(
                    value=val,
                    declared_type=declared_type,
                    scope_depth=stmt.scope_depth,
                    created_tick=self.result.ticks,
                )
                synced += 1
            self.result.logs.append(
                f"[ALIGN] All-Hands Alignment (`====`) complete on line {stmt.line}: "
                f"synchronized {synced} variable(s) across scope to `{self._format_val(val)}`."
            )
            return

        if name in self.slots and self.slots[name].frozen:
            if stmt.terminator == "!!!":
                self.result.audit_score += 25
                self.slots[name].value = val
                self.result.logs.append(
                    f"[DESPERATE-OVERRIDE] Line {stmt.line}: `!!!` shattered `const` immutability of `{name}` "
                    f"(audit_score={self.result.audit_score})."
                )
                return
            raise ASlashRuntimeError(
                f"ImmutableViolationError: `{name}` is frozen as `const`. "
                "End your statement with `!!!` if you are desperate enough to break immutability.",
                code="E-CODA",
                error_type="ImmutableViolationError",
                line=stmt.line,
                offset_line=self._offset_line(stmt.line),
            )

        if name in self.slots:
            self.slots[name].value = val
        else:
            self.slots[name] = MemorySlot(
                value=val,
                declared_type=declared_type,
                scope_depth=stmt.scope_depth,
                created_tick=self.result.ticks,
            )

    def _exec_block(self, stmts: list[Stmt]) -> None:
        for stmt in stmts:
            if self._returning:
                break
            self._exec_stmt(stmt)

    def _exec_stmt(self, stmt: Stmt, *, from_deferred: bool = False) -> None:
        # Defer `...` statements until after exit/return (LIFO)
        if stmt.terminator == "..." and not from_deferred:
            self.deferred_stmts.append(stmt)
            self.result.logs.append(
                f"[DEFER-...] Line {stmt.line}: Passive-aggressive `...` deferred `{stmt.kind}` until after exit."
            )
            return

        # Hesitant `?` terminator: 50% chance to skip
        if stmt.terminator == "?" and not self.heisenbug and self.rng.random() < 0.5:
            self.result.logs.append(
                f"[HESITANT-?] Line {stmt.line}: You're asking me? How should I know whether to execute this? (Skipped)"
            )
            return

        if not self._tick(stmt):
            return

        if stmt.kind == "import":
            pkg = stmt.data["package"]
            if "math-add" in pkg:
                self.math_add_imported = True
                self.result.logs.append(
                    "[IMPORT] Loaded `@aslash/math-add-v3` (transitive dep: `@aslash/undefined` — "
                    "please troubleshoot errors in JavaScript forums)."
                )
            elif "cirno" in pkg:
                self.cirno_mode = True
                self.result.logs.append("[IMPORT] Loaded `@aslash/cirno` — Strongest Arithmetic Engine active (⑨).")
            elif "monika" in pkg:
                self.monika_imported = True
                self.result.logs.append("[IMPORT] Loaded `@aslash/monika` — Just Monika.")
            elif pkg.lower() in ("undefined", "@aslash/undefined"):
                self.result.logs.append("[IMPORT] Imported `Undefined` for maximum search-engine ambiguity.")
            return

        if stmt.kind == "let_mut":
            val = self._eval_expr(stmt.data["expr"], stmt.scope_depth, stmt.line)
            self._assign_value(
                stmt.data["name"],
                stmt.data["op"],
                val,
                stmt,
                declared_type=stmt.data.get("declared_type", "any"),
            )
            return

        if stmt.kind == "assign":
            name = stmt.data["name"]
            if name in ("true", "false"):
                val = self._eval_expr(stmt.data["expr"], stmt.scope_depth, stmt.line)
                self.slots[name].value = self._truthy(val)
                formatted_bool = self._format_val(self.slots[name].value)
                self.result.logs.append(
                    f"[MUTABLE-BOOL] Line {stmt.line}: Mutated global boolean `{name}` to `{formatted_bool}`!"
                )
                return
            val = self._eval_expr(stmt.data["expr"], stmt.scope_depth, stmt.line)
            self._assign_value(name, stmt.data["op"], val, stmt)
            return

        if stmt.kind in ("rebrand", "transition"):
            old_name = stmt.data["old"]
            new_name = stmt.data["new"]
            if old_name not in self.slots:
                old_val: Any = POLITE_NULL
                old_depth = stmt.scope_depth
            else:
                old_slot = self.slots.pop(old_name)
                old_val = old_slot.value
                old_depth = old_slot.scope_depth
            self.slots[new_name] = MemorySlot(
                value=old_val,
                scope_depth=old_depth,
                frozen=True,
                frozen_via=stmt.kind,
                created_tick=self.result.ticks,
            )
            if stmt.kind == "transition":
                self.deadnames[old_name] = new_name
                self.result.logs.append(f"[TRANSITION] `{old_name}` gracefully transitioned to immutable `{new_name}`.")
            else:
                self.rebranded_old[old_name] = new_name
                self.result.logs.append(
                    f"[REBRAND] Enterprise Rebrand complete: `{old_name}` is now frozen as `{new_name}`."
                )
            return

        if stmt.kind == "print":
            val = self._eval_expr(stmt.data["expr"], stmt.scope_depth, stmt.line)
            self.result.stdout.append(self._format_val(val))
            return

        if stmt.kind == "drop":
            var_name = stmt.data["name"]
            if self.lifelong_mode:
                raise ASlashRuntimeError(
                    f"You promised we would play in a band for life! "
                    f"('lifelong variable `{var_name}` cannot be dropped — simulated OOM approaching)",
                    code="E-LIFELONG",
                    error_type="LifelongRefusalError",
                    line=stmt.line,
                    offset_line=self._offset_line(stmt.line),
                )
            self.slots.pop(var_name, None)
            return

        if stmt.kind == "panic":
            msg = self._format_val(self._eval_expr(stmt.data["expr"], stmt.scope_depth, stmt.line))
            self.result.triggered_panic = msg
            raise ASlashRuntimeError(
                f"PANIC: {msg}",
                code="E-CODA",
                error_type="SuperEventPanic",
                line=stmt.line,
                offset_line=self._offset_line(stmt.line),
            )

        if stmt.kind == "return":
            self.result.return_value = self._eval_expr(stmt.data["expr"], stmt.scope_depth, stmt.line)
            self._returning = True
            return

        if stmt.kind == "if":
            cond_val = self._eval_expr(stmt.data["cond"], stmt.scope_depth, stmt.line)
            branch = self._truthy(cond_val)
            if stmt.data.get("gaslight_inverted"):
                branch = not branch
                self.result.logs.append(
                    f"[GASLIGHT-EXEC] Line {stmt.line}: Executed silently inverted `if` branch 'for your safety'."
                )
            if branch:
                self._exec_block(stmt.data["body"])
            elif stmt.data.get("else_body"):
                self._exec_block(stmt.data["else_body"])
            return

        if stmt.kind == "while":
            guard = 0
            while self._truthy(self._eval_expr(stmt.data["cond"], stmt.scope_depth, stmt.line)):
                guard += 1
                if guard > 32:
                    raise ASlashRuntimeError(
                        "Infinite loop stalled in Fermata! Terminated after 32 iterations.",
                        code="E-FERMATA",
                        error_type="FermataLoopError",
                        line=stmt.line,
                        offset_line=self._offset_line(stmt.line),
                    )
                self._exec_block(stmt.data["body"])
                if self._returning:
                    break
            return

        if stmt.kind == "spellcard":
            try:
                self._exec_block(stmt.data["body"])
            except ASlashRuntimeError as exc:
                self.result.logs.append(f"[SPELLCARD] Caught `{exc.error_type}` inside SpellCard barrier!")
                if stmt.data.get("catch_body"):
                    self._exec_block(stmt.data["catch_body"])
            return

        if stmt.kind == "gaslight_noop":
            return

    def run(self, parsed: ParseResult) -> ExecutionResult:
        try:
            self._exec_block(parsed.statements)
        except ASlashRuntimeError as exc:
            if self.cirno_mode:
                self.result.errors.append(f"{exc}\n  Pichuun! Completely battered and bruised. (⑨)")
            else:
                prefix = "[BLACKENED-RUNTIME] " if self.dark_mode else ""
                self.result.errors.append(f"{prefix}{exc}")

        # Resolve `later` quantum booleans right before shutdown
        for lv in self.later_values:
            lv.resolved = self.rng.choice([True, False])
            resolved_str = "true" if lv.resolved else "false"
            self.result.logs.append(
                f"[QUANTUM-EXIT] `{lv.label}` finally decided right before exit -> `{resolved_str}`."
            )

        # Execute deferred `...` statements LIFO AFTER return/exit!
        if self.deferred_stmts:
            self._returning = False
            for d_stmt in reversed(self.deferred_stmts):
                try:
                    self._exec_stmt(d_stmt, from_deferred=True)
                except ASlashRuntimeError as exc:
                    self.result.errors.append(str(exc))

        self.result.variables = {
            k: self._format_val(slot.value) for k, slot in self.slots.items() if k not in ("true", "false", "null")
        }
        return self.result
