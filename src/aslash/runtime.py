"""Cursed yet Genuinely Usable Runtime Engine for A\\ (A-Slash).

Real programming capabilities:
- Functions (`fn`), recursion, call-stack frames, and return values
- Loops (`for`, `while`), `break`, `continue`, array element mutation
- Boolean ops (`and`/`or`/`not`), modulo `%`, integer division `//`, unary `-`
- Built-in stdlib (`len`, `str`, `int`, `float`, `typeof`, `range`, `push`, `pop`,
  `abs`, `min`, `max`, `cmp_lt`, `cmp_le`, `cmp_gt`, `cmp_ge`, `cmp_eq`, `input`)
- Real local `.403` multi-file module imports (`import "./helper.403";`)
- `#[pinned]` annotation to protect critical variables from rot & Proactive GC

Preserved cursed mechanics:
- Runtime string erasure on raw `<`, `>`, `=` (`10 < 2` is `true`!)
- Five-valued quantum logic (`true`, `false`, `maybe`, `later`, `works_on_my_machine`)
- 0.5-based array indexing with integer half-splicing/averaging (and optional chaos offset)
- Corporate `rebrand` -> `LegacyBrandError` & respectful `transition` -> `DeadnameError`
- `'lifelong` ownership (MyGO "play in a band for life!" refusal on `drop()`)
- Memory Late-Fee (compound-interest number rot & string decay)
- Proactive Backstabbing GC (frees the hottest unpinned mutable global into `PoliteNull`)
- 20 TPS single-threaded fake `async/await` with overload instruction dropping
- Legacy 1.8.9 bug-to-Stable-API fossilization
- `@aslash/cirno` ⑨ arithmetic (`1 + 1 = 9`, `> 9` `BakaOverflow`, `SpellCard`)
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import random
import re
import select
import sys
import time
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any

from .events import decompose_114514
from .lexer_parser import ParseResult, Stmt, parse_source
from .net import (
    DEFAULT_TIMEOUT,
    net_dns_lookup,
    net_http_request,
    net_http_serve_once,
    net_json_loads,
    net_tcp_probe,
    net_tcp_send,
    net_url_decode,
    net_url_encode,
    net_url_parse,
)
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


class _BreakSignal(Exception):
    pass


class _ContinueSignal(Exception):
    pass


class _ReturnSignal(Exception):
    def __init__(self, value: Any) -> None:
        self.value = value


@dataclass
class UserFunction:
    name: str
    params: list[str]
    body: list[Stmt]
    return_type: str = "any"
    defined_line: int = 1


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
    pinned: bool = False
    created_tick: int = 0
    reads: int = 0


@dataclass
class ExecutionResult:
    stdout: list[str] = field(default_factory=list)
    logs: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    return_value: Any = None
    elapsed_ms: float = 0.0
    ticks: int = 0
    dropped_instructions: int = 0
    gc_victims: list[str] = field(default_factory=list)
    audit_score: int = 0
    triggered_panic: str | None = None
    promoted_legacy_bugs: list[str] = field(default_factory=list)
    variables: dict[str, Any] = field(default_factory=dict)
    imported_files: list[str] = field(default_factory=list)


def _read_single_key_tty(prompt: str = "") -> str:
    """Read a single keypress (including arrow keys) on an interactive TTY without Enter."""
    if os.name == "nt":
        import msvcrt

        if prompt:
            sys.stdout.write(prompt)
            sys.stdout.flush()
        ch = msvcrt.getwch()  # type: ignore[attr-defined]
        if ch in ("\x03", "\x04"):
            return "q"
        if ch in ("\x00", "\xe0"):
            code = msvcrt.getwch()  # type: ignore[attr-defined]
            return {"H": "up", "P": "down", "K": "left", "M": "right"}.get(code, "")
        return ch.lower()

    import termios
    import tty

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd)
        new_settings = termios.tcgetattr(fd)
        new_settings[3] = new_settings[3] & ~termios.ECHO
        termios.tcsetattr(fd, termios.TCSANOW, new_settings)
        if prompt:
            sys.stdout.write(prompt)
            sys.stdout.flush()
        raw_b = os.read(fd, 1)
        if not raw_b:
            return "q"
        ch = raw_b.decode("utf-8", errors="ignore")
        if ch in ("\x03", "\x04"):
            return "q"
        if ch == "\x1b":
            ready, _, _ = select.select([fd], [], [], 0.05)
            if ready:
                nxt = os.read(fd, 1).decode("utf-8", errors="ignore")
                if nxt in ("[", "O"):
                    ready2, _, _ = select.select([fd], [], [], 0.05)
                    if ready2:
                        arrow = os.read(fd, 1).decode("utf-8", errors="ignore")
                        return {"A": "up", "B": "down", "C": "right", "D": "left"}.get(arrow, "")
            return "esc"
        return ch.lower()
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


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
        source_dir: Path | None = None,
        source_name: str = "",
        input_fn: Callable[[str], str] | None = None,
        key_fn: Callable[[str], str] | None = None,
        on_print: Callable[[str], None] | None = None,
        is_tty: bool | None = None,
        runtime_env: dict[str, str] | None = None,
        o3_enabled: bool = False,
        blahaj_jit: bool = False,
        highspec_mode: bool = False,
    ) -> None:
        self.sandbox = sandbox
        self.now = now
        self.seed = seed
        self.rng = random.Random(seed)
        self.fast = fast
        self.heisenbug = heisenbug
        self.bool_flipped = bool_flipped
        self.chaos_index = chaos_index
        self.cirno_mode = force_cirno
        self.legacy189_mode = force_legacy189
        self.lifelong_mode = force_lifelong
        self.o3_enabled = o3_enabled
        self.blahaj_jit = blahaj_jit
        self.highspec_mode = highspec_mode
        self.enable_gc = enable_gc and not heisenbug
        self.enable_rot = enable_rot and not heisenbug and not blahaj_jit and not o3_enabled
        self.dark_mode = dark_mode
        self.source_dir = (source_dir or Path.cwd()).resolve()
        self.source_name = source_name
        self.input_fn = input_fn or input
        self.key_fn = key_fn
        self.on_print = on_print
        self.is_tty = bool(sys.stdout.isatty()) if is_tty is None else is_tty
        self.runtime_env = dict(os.environ) if runtime_env is None else dict(runtime_env)

        self.index_base: float = float(now.second % 13) if chaos_index else 0.5
        self.math_add_imported: bool = False
        self.monika_imported: bool = False
        self._memo_cache: dict[tuple[str, tuple[Any, ...]], Any] = {}
        self._split_cache: dict[tuple[str, str, bool], tuple[str, str] | None] = {}
        self.later_branches: list[tuple[int, LaterValue, list[Stmt]]] = []
        self.triggered_legacy_sigs: set[str] = set()

        # Mutable global booleans! `true == false;` is valid A\ code!
        true_val = (not True) if (bool_flipped and not heisenbug) else True
        false_val = (not False) if (bool_flipped and not heisenbug) else False
        self.slots: dict[str, MemorySlot] = {
            "true": MemorySlot(value=true_val, declared_type="bool", scope_depth=0, pinned=True),
            "false": MemorySlot(value=false_val, declared_type="bool", scope_depth=0, pinned=True),
            "null": MemorySlot(value=POLITE_NULL, declared_type="null", scope_depth=0, pinned=True),
        }
        self.call_stack: list[dict[str, MemorySlot]] = [self.slots]
        self.functions: dict[str, UserFunction] = {}
        self.loaded_modules: set[Path] = set()
        self.rebranded_old: dict[str, str] = {}
        self.deadnames: dict[str, str] = {}
        self.deferred_stmts: list[Stmt] = []
        self.later_values: list[LaterValue] = []
        self.result = ExecutionResult()
        self._returning = False

    def _current_frame(self) -> dict[str, MemorySlot]:
        return self.call_stack[-1]

    def _offset_line(self, line: int) -> int:
        delta = self.rng.randint(-30, 30)
        if delta == 0:
            delta = 13
        return max(1, line + delta)

    def _tick(self, stmt: Stmt) -> bool:
        """Advance single-threaded 20 TPS execution clock; returns False if instruction was dropped."""
        self.result.ticks += 1
        if self.highspec_mode and not self.heisenbug:
            # HighSpec intentionally burns real extra cycles while boasting it's high-spec!
            _ = sum(i * i for i in range(180))
        if not self.fast and not self.heisenbug:
            time.sleep(self.rng.uniform(0.005, 0.025))

        # 20 TPS overload instruction dropping (Legacy 1.8.9; disabled under unlocked -O3)
        if not self.heisenbug and not self.o3_enabled:
            overload_threshold = 3 if self.legacy189_mode else 500000
            drop_prob = 0.25 if self.legacy189_mode else 0.05
            if self.result.ticks > overload_threshold and self.rng.random() < drop_prob:
                self.result.dropped_instructions += 1
                self.result.logs.append(
                    f"[20-TPS] Can't keep up! Running at {round(self.rng.uniform(7.5, 16.4), 1)} TPS — "
                    f"quietly dropped `{stmt.kind}` statement on line {stmt.line}."
                )
                return False

        # Memory Late-Fee: un-freed, un-pinned global numbers rot with compound interest every tick
        if self.enable_rot and self.result.ticks >= 2 and len(self.call_stack) == 1:
            for name, slot in self.slots.items():
                if name in ("true", "false", "null") or slot.frozen or slot.pinned:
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

        # Proactive Backstabbing GC: frees the HOTTEST unpinned global variable!
        if self.enable_gc and len(self.call_stack) == 1 and self.result.ticks >= 5 and (self.result.ticks % 5 == 0):
            candidates = [
                (name, slot)
                for name, slot in self.slots.items()
                if name not in ("true", "false", "null")
                and not slot.pinned
                and not isinstance(slot.value, PoliteNull)
                and slot.reads > 0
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

    def _find_slot(self, name: str) -> MemorySlot | None:
        # Search innermost call frame outward to global frame
        for frame in reversed(self.call_stack):
            if name in frame:
                return frame[name]
        return None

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
        if shout_key != name and shout_key.isupper():
            shout_slot = self._find_slot(shout_key)
            if shout_slot is not None:
                shout_slot.reads += 1
                self.result.logs.append(f"[SHOUT-SCOPE] `{shout_key}` shouted over `{name}` across scope boundary.")
                return shout_slot.value

        slot = self._find_slot(name)
        if slot is not None:
            if (
                len(self.call_stack) == 1
                and slot.scope_depth != scope_depth
                and name not in ("true", "false", "null")
                and not name.isupper()
            ):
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

    def _to_number(self, val: Any) -> float:
        if isinstance(val, bool):
            return 1.0 if val else 0.0
        if isinstance(val, (int, float)):
            return float(val)
        try:
            return float(str(val))
        except ValueError:
            return 0.0

    def _index_array(self, arr: list[Any], idx_val: Any, line: int) -> Any:
        try:
            idx = float(idx_val)
        except (TypeError, ValueError):
            return POLITE_NULL

        pos = idx - self.index_base
        if pos < 0 or pos > len(arr) - 1:
            sig = f"OutOfBounds@{self.index_base}"
            self.triggered_legacy_sigs.add(sig)
            promoted, seen = self.sandbox.record_legacy_error(sig, self.source_name)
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

    def _call_function(self, name: str, arg_exprs: list[str], scope_depth: int, line: int) -> Any:
        args = [self._eval_expr(a, scope_depth, line) for a in arg_exprs if a.strip() != ""]

        # Built-in standard library functions
        if name == "len":
            target = args[0] if args else []
            return len(target) if isinstance(target, (list, str)) else 0
        if name == "str":
            return self._format_val(args[0]) if args else ""
        if name == "int":
            return int(self._to_number(args[0])) if args else 0
        if name == "float":
            return self._to_number(args[0]) if args else 0.0
        if name == "abs":
            return abs(self._to_number(args[0])) if args else 0
        if name == "floor":
            return math.floor(self._to_number(args[0])) if args else 0
        if name == "ceil":
            return math.ceil(self._to_number(args[0])) if args else 0
        if name == "min":
            return min(args, key=self._to_number) if args else POLITE_NULL
        if name == "max":
            return max(args, key=self._to_number) if args else POLITE_NULL
        if name == "typeof":
            val = args[0] if args else POLITE_NULL
            if isinstance(val, PoliteNull):
                return "PoliteNull"
            if isinstance(val, bool):
                return "bool"
            if isinstance(val, int):
                return "i64"
            if isinstance(val, float):
                return "f64"
            if isinstance(val, list):
                return "arr"
            return "str"
        if name == "range":
            if len(args) == 1:
                return list(range(int(self._to_number(args[0]))))
            if len(args) == 2:
                return list(range(int(self._to_number(args[0])), int(self._to_number(args[1]))))
            if len(args) >= 3:
                return list(
                    range(
                        int(self._to_number(args[0])),
                        int(self._to_number(args[1])),
                        int(self._to_number(args[2])),
                    )
                )
            return []
        if name == "push":
            if len(args) >= 2 and isinstance(args[0], list):
                args[0].append(args[1])
                return len(args[0])
            return POLITE_NULL
        if name == "pop":
            if args and isinstance(args[0], list) and args[0]:
                return args[0].pop()
            return POLITE_NULL
        if name == "cmp_lt":
            return self._to_number(args[0]) < self._to_number(args[1]) if len(args) >= 2 else False
        if name == "cmp_le":
            return self._to_number(args[0]) <= self._to_number(args[1]) if len(args) >= 2 else False
        if name == "cmp_gt":
            return self._to_number(args[0]) > self._to_number(args[1]) if len(args) >= 2 else False
        if name == "cmp_ge":
            return self._to_number(args[0]) >= self._to_number(args[1]) if len(args) >= 2 else False
        if name == "cmp_eq":
            return self._to_number(args[0]) == self._to_number(args[1]) if len(args) >= 2 else False
        if name == "input":
            prompt = self._format_val(args[0]) if args else ""
            try:
                return self.input_fn(prompt)
            except EOFError:
                return ""
        if name == "read_key":
            prompt = self._format_val(args[0]) if args else ""
            if self.key_fn is not None:
                return self.key_fn(prompt)
            if self.input_fn is input and sys.stdin.isatty():
                return _read_single_key_tty(prompt)
            try:
                raw = self.input_fn(prompt)
            except EOFError:
                return "q"
            return raw.strip().lower()
        if name == "rand_int":
            lo = int(self._to_number(args[0])) if args else 0
            hi = int(self._to_number(args[1])) if len(args) >= 2 else lo
            if lo > hi:
                lo, hi = hi, lo
            return self.rng.randint(lo, hi)
        if name == "clear_screen":
            if self.on_print is not None and self.is_tty:
                sys.stdout.write("\x1b[2J\x1b[H")
                sys.stdout.flush()
            return ""
        if name == "colorize":
            text = self._format_val(args[0]) if args else ""
            code = self._format_val(args[1]) if len(args) >= 2 else ""
            if self.is_tty and code:
                return f"\x1b[{code}m{text}\x1b[0m"
            return text
        if name == "homo":
            num = int(self._to_number(args[0])) if args else 114514
            expr_114 = decompose_114514(num)
            self.result.logs.append(
                f"[114514-DECOMPOSE] Decomposed `{num}` -> `{expr_114}` (Yarimasune! Would you like some black tea?)"
            )
            return expr_114

        # Standard library string, map, JSON, SHA-256, env & sandboxed artifact I/O primitives
        if name == "split":
            text = self._format_val(args[0]) if args else ""
            sep = self._format_val(args[1]) if len(args) >= 2 else " "
            return text.split(sep) if sep else list(text)
        if name == "join":
            items = args[0] if args and isinstance(args[0], list) else []
            sep = self._format_val(args[1]) if len(args) >= 2 else ""
            return sep.join(self._format_val(x) for x in items)
        if name == "trim":
            return self._format_val(args[0]).strip() if args else ""
        if name == "lstrip":
            text = self._format_val(args[0]) if args else ""
            chars = self._format_val(args[1]) if len(args) >= 2 else None
            return text.lstrip(chars)
        if name == "rstrip":
            text = self._format_val(args[0]) if args else ""
            chars = self._format_val(args[1]) if len(args) >= 2 else None
            return text.rstrip(chars)
        if name == "startswith":
            return self._format_val(args[0]).startswith(self._format_val(args[1])) if len(args) >= 2 else False
        if name == "endswith":
            return self._format_val(args[0]).endswith(self._format_val(args[1])) if len(args) >= 2 else False
        if name == "contains":
            if len(args) < 2:
                return False
            if isinstance(args[0], list):
                return args[1] in args[0]
            return self._format_val(args[1]) in self._format_val(args[0])
        if name == "index_of":
            if len(args) < 2:
                return -1
            return self._format_val(args[0]).find(self._format_val(args[1]))
        if name == "substr":
            text = self._format_val(args[0]) if args else ""
            start = int(self._to_number(args[1])) if len(args) >= 2 else 0
            if len(args) >= 3:
                end = int(self._to_number(args[2]))
                return text[start:end]
            return text[start:]
        if name == "replace":
            if len(args) < 3:
                return self._format_val(args[0]) if args else ""
            return self._format_val(args[0]).replace(self._format_val(args[1]), self._format_val(args[2]))
        if name == "lower":
            return self._format_val(args[0]).lower() if args else ""
        if name == "upper":
            return self._format_val(args[0]).upper() if args else ""
        if name == "map_new":
            return {}
        if name == "map_get":
            if len(args) >= 2 and isinstance(args[0], dict):
                default = args[2] if len(args) >= 3 else POLITE_NULL
                return args[0].get(self._format_val(args[1]), default)
            return POLITE_NULL
        if name == "map_set":
            if len(args) >= 3 and isinstance(args[0], dict):
                args[0][self._format_val(args[1])] = args[2]
                return args[2]
            return POLITE_NULL
        if name == "map_has":
            if len(args) >= 2 and isinstance(args[0], dict):
                return self._format_val(args[1]) in args[0]
            return False
        if name == "map_keys":
            return list(args[0].keys()) if args and isinstance(args[0], dict) else []
        if name == "json_dumps":
            return json.dumps(args[0], indent=2) + "\n" if args else "null\n"
        if name == "json_dumps_canonical":
            return json.dumps(args[0], sort_keys=True, separators=(",", ":")) if args else "null"
        if name == "json_loads":
            text = self._format_val(args[0]) if args else ""
            val, err = net_json_loads(text, POLITE_NULL)
            if err:
                self.result.logs.append(err)
            return val
        if name == "url_encode":
            return net_url_encode(args[0]) if args else ""
        if name == "url_decode":
            return net_url_decode(self._format_val(args[0])) if args else ""
        if name == "url_parse":
            return net_url_parse(self._format_val(args[0])) if args else net_url_parse("")
        if name == "http_request":
            method = self._format_val(args[0]) if args else "GET"
            url = self._format_val(args[1]) if len(args) >= 2 else ""
            body_arg = args[2] if len(args) >= 3 and not isinstance(args[2], PoliteNull) else None
            headers_arg = args[3] if len(args) >= 4 and isinstance(args[3], dict) else None
            timeout_arg = self._to_number(args[4]) if len(args) >= 5 else DEFAULT_TIMEOUT
            resp_map, net_logs = net_http_request(method, url, body=body_arg, headers=headers_arg, timeout=timeout_arg)
            self.result.logs.extend(net_logs)
            return resp_map
        if name == "http_get":
            url = self._format_val(args[0]) if args else ""
            headers_arg = args[1] if len(args) >= 2 and isinstance(args[1], dict) else None
            timeout_arg = self._to_number(args[2]) if len(args) >= 3 else DEFAULT_TIMEOUT
            resp_map, net_logs = net_http_request("GET", url, headers=headers_arg, timeout=timeout_arg)
            self.result.logs.extend(net_logs)
            return resp_map
        if name == "http_post":
            url = self._format_val(args[0]) if args else ""
            body_arg = args[1] if len(args) >= 2 and not isinstance(args[1], PoliteNull) else ""
            headers_arg = args[2] if len(args) >= 3 and isinstance(args[2], dict) else None
            timeout_arg = self._to_number(args[3]) if len(args) >= 4 else DEFAULT_TIMEOUT
            resp_map, net_logs = net_http_request("POST", url, body=body_arg, headers=headers_arg, timeout=timeout_arg)
            self.result.logs.extend(net_logs)
            return resp_map
        if name == "dns_lookup":
            host = self._format_val(args[0]) if args else ""
            ip_addr, err = net_dns_lookup(host)
            if err:
                self.result.logs.append(err)
            return ip_addr
        if name == "tcp_probe":
            host = self._format_val(args[0]) if args else ""
            port = int(self._to_number(args[1])) if len(args) >= 2 else 80
            timeout_arg = self._to_number(args[2]) if len(args) >= 3 else 3.0
            return net_tcp_probe(host, port, timeout=timeout_arg)
        if name == "tcp_send":
            host = self._format_val(args[0]) if args else ""
            port = int(self._to_number(args[1])) if len(args) >= 2 else 80
            payload = self._format_val(args[2]) if len(args) >= 3 else ""
            timeout_arg = self._to_number(args[3]) if len(args) >= 4 else 5.0
            max_bytes = int(self._to_number(args[4])) if len(args) >= 5 else 65536
            return net_tcp_send(host, port, payload, timeout=timeout_arg, max_bytes=max_bytes)
        if name == "http_serve_once":
            host = self._format_val(args[0]) if args else "127.0.0.1"
            port = int(self._to_number(args[1])) if len(args) >= 2 else 8403
            status_code = int(self._to_number(args[2])) if len(args) >= 3 else 403
            body_text = self._format_val(args[3]) if len(args) >= 4 else "403 Forbidden by A\\\n"
            ctype = self._format_val(args[4]) if len(args) >= 5 else "text/plain; charset=utf-8"
            timeout_arg = self._to_number(args[5]) if len(args) >= 6 else 15.0
            return net_http_serve_once(
                host,
                port,
                status_code,
                body_text,
                content_type=ctype,
                timeout=timeout_arg,
            )
        if name == "sha256":
            text = self._format_val(args[0]) if args else ""
            return hashlib.sha256(text.encode("utf-8")).hexdigest()
        if name == "env_get":
            key = self._format_val(args[0]) if args else ""
            default = self._format_val(args[1]) if len(args) >= 2 else ""
            return self.runtime_env.get(key, default)
        if name == "path_name":
            return Path(self._format_val(args[0])).name if args else ""
        if name == "path_parent":
            return str(Path(self._format_val(args[0])).resolve().parent) if args else str(self.source_dir)
        if name == "read_file":
            target = Path(self._format_val(args[0])) if args else Path("")
            if not target.is_absolute():
                target = (self.source_dir / target).resolve()
            if not target.exists():
                raise ASlashRuntimeError(
                    f"FileNotFoundError: Cannot read `{target}`.",
                    code="E-OBLIVION",
                    error_type="FileNotFoundError",
                    line=line,
                    offset_line=self._offset_line(line),
                )
            return target.read_text(encoding="utf-8")
        if name == "write_sandbox_artifact":
            if len(args) < 2:
                return ""
            stem = Path(self._format_val(args[0])).stem
            payload = self._format_val(args[1])
            dest = self.sandbox.write_artifact(stem, payload, suffix=".banned")
            return str(dest)

        # User-defined `fn`
        fn = self.functions.get(name)
        if fn is None:
            raise ASlashRuntimeError(
                f"UndefinedFunctionError: Function `{name}` does not exist.",
                code="E-OBLIVION",
                error_type="UndefinedFunctionError",
                line=line,
                offset_line=self._offset_line(line),
            )

        if len(self.call_stack) > 128:
            raise ASlashRuntimeError(
                f"StackOverflowError: Call depth exceeded 128 in `{name}`.",
                code="E-FERMATA",
                error_type="StackOverflowError",
                line=line,
                offset_line=self._offset_line(line),
            )

        # Real `-O3` pure-function memoization cache (makes recursive fib(18) ~500x faster!)
        memo_key: tuple[str, tuple[Any, ...]] | None = None
        if self.o3_enabled and all(isinstance(a, (int, float, str, bool)) for a in args):
            memo_key = (name, tuple((type(a).__name__, a) for a in args))
            if memo_key in self._memo_cache:
                return self._memo_cache[memo_key]

        local_frame: dict[str, MemorySlot] = {}
        for idx, param_name in enumerate(fn.params):
            val = args[idx] if idx < len(args) else POLITE_NULL
            local_frame[param_name] = MemorySlot(
                value=val,
                declared_type="any",
                scope_depth=scope_depth,
                pinned=True,
                created_tick=self.result.ticks,
            )

        self.call_stack.append(local_frame)
        ret_val: Any = POLITE_NULL
        try:
            self._exec_block(fn.body)
        except _ReturnSignal as ret:
            ret_val = ret.value
        finally:
            self.call_stack.pop()
        if memo_key is not None:
            self._memo_cache[memo_key] = ret_val
        return ret_val

    def _eval_expr(self, expr: str, scope_depth: int, line: int) -> Any:
        s = expr.strip()
        if s.startswith("await "):
            s = s[6:].strip()
            if not self.fast and not self.heisenbug:
                time.sleep(self.rng.uniform(0.003, 0.015))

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

        # Logical OR / AND (lowest precedence)
        for op in (" or ", "||"):
            split = self._split_top_level(s, op)
            if split is not None:
                lhs = self._eval_expr(split[0], scope_depth, line)
                if self._truthy(lhs):
                    return True
                return self._truthy(self._eval_expr(split[1], scope_depth, line))

        for op in (" and ", "&&"):
            split = self._split_top_level(s, op)
            if split is not None:
                lhs = self._eval_expr(split[0], scope_depth, line)
                if not self._truthy(lhs):
                    return False
                return self._truthy(self._eval_expr(split[1], scope_depth, line))

        if s.startswith("not "):
            return not self._truthy(self._eval_expr(s[4:], scope_depth, line))

        # Comparison operators (NOTE: `=` is equality comparison in A\!)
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

        # Bitwise OR, XOR, AND, and shifts (lower precedence than arithmetic, higher than comparisons)
        for op in ("|", "^", "&"):
            split = self._split_top_level(s, op, rightmost=True)
            if split is not None and split[0].strip():
                lhs = self._eval_expr(split[0], scope_depth, line)
                rhs = self._eval_expr(split[1], scope_depth, line)
                return self._apply_arith(op, lhs, rhs, line)

        for op in ("<<", ">>"):
            split = self._split_top_level(s, op, rightmost=True)
            if split is not None and split[0].strip():
                lhs = self._eval_expr(split[0], scope_depth, line)
                rhs = self._eval_expr(split[1], scope_depth, line)
                return self._apply_arith(op, lhs, rhs, line)

        # Arithmetic operators (+, -, *, /, //, %)
        for op in ("+", "-"):
            split = self._split_top_level(s, op, rightmost=True)
            if split is not None and split[0].strip():
                lhs = self._eval_expr(split[0], scope_depth, line)
                rhs = self._eval_expr(split[1], scope_depth, line)
                return self._apply_arith(op, lhs, rhs, line)

        for op in ("//", "*", "/", "%"):
            split = self._split_top_level(s, op, rightmost=True)
            if split is not None and split[0].strip():
                lhs = self._eval_expr(split[0], scope_depth, line)
                rhs = self._eval_expr(split[1], scope_depth, line)
                return self._apply_arith(op, lhs, rhs, line)

        # Unary minus and bitwise NOT (lower precedence than `**`, so `-2 ** 2 == -4`)
        if s.startswith("-") and len(s) > 1 and not re.fullmatch(r"-\d+(?:\.\d+)?", s):
            inner_val = self._eval_expr(s[1:], scope_depth, line)
            num_val = self._to_number(inner_val)
            return -int(num_val) if isinstance(inner_val, int) and not isinstance(inner_val, bool) else -num_val

        if s.startswith("~") and len(s) > 1:
            inner_val = self._eval_expr(s[1:], scope_depth, line)
            return ~int(self._to_number(inner_val))

        # Exponentiation `**` (right-associative: `2 ** 3 ** 2 == 512`)
        split = self._split_top_level(s, "**", rightmost=False)
        if split is not None and split[0].strip():
            lhs = self._eval_expr(split[0], scope_depth, line)
            rhs = self._eval_expr(split[1], scope_depth, line)
            return self._apply_arith("**", lhs, rhs, line)

        # Array literal
        if s.startswith("[") and s.endswith("]"):
            inner = s[1:-1].strip()
            if not inner:
                return []
            parts = self._split_args(inner)
            return [self._eval_expr(p, scope_depth, line) for p in parts]

        # String literal (with escape decoding)
        if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
            raw_str = s[1:-1]
            return raw_str.replace("\\n", "\n").replace("\\t", "\t").replace('\\"', '"').replace("\\\\", "\\")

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
            if num in (114514, 1919810):
                self.result.logs.append(
                    f"[114514-AUDIT] Line {line}: Iconic constant `{num}` detected. "
                    "Heap smells faintly of black tea. The Golden Age has arrived (Yarimasune!)."
                )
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

        # Function call expression: `name(arg1, arg2, ...)`
        m_call = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\((.*)\)$", s)
        if m_call:
            fn_name = m_call.group(1)
            raw_args = m_call.group(2).strip()
            arg_list = self._split_args(raw_args) if raw_args else []
            return self._call_function(fn_name, arg_list, scope_depth, line)

        # Array indexing: `arr[expr]`
        m_idx = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\[(.+)\]$", s)
        if m_idx:
            arr_val = self._lookup(m_idx.group(1), scope_depth, line)
            idx_val = self._eval_expr(m_idx.group(2), scope_depth, line)
            if isinstance(arr_val, list):
                return self._index_array(arr_val, idx_val, line)
            if isinstance(arr_val, str):
                return self._index_array(list(arr_val), idx_val, line)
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
            if (
                isinstance(lhs, (int, float))
                and isinstance(rhs, (int, float))
                and not isinstance(lhs, bool)
                and not isinstance(rhs, bool)
            ):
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

        # String concatenation
        if op == "+" and (isinstance(lhs, str) or isinstance(rhs, str)):
            return self._format_val(lhs) + self._format_val(rhs)

        if (
            isinstance(lhs, (int, float))
            and isinstance(rhs, (int, float))
            and not isinstance(lhs, bool)
            and not isinstance(rhs, bool)
        ):
            return self._raw_numeric_op(op, lhs, rhs, line)

        return f"{self._format_val(lhs)}{op}{self._format_val(rhs)}"

    def _raw_numeric_op(self, op: str, lhs: int | float, rhs: int | float, line: int) -> int | float:
        if op == "+":
            return lhs + rhs
        if op == "-":
            return lhs - rhs
        if op == "*":
            return lhs * rhs
        if op == "**":
            return lhs**rhs
        if op == "&":
            return int(lhs) & int(rhs)
        if op == "|":
            return int(lhs) | int(rhs)
        if op == "^":
            return int(lhs) ^ int(rhs)
        if op in ("<<", ">>"):
            shift = int(rhs)
            if shift < 0:
                raise ASlashRuntimeError(
                    f"NegativeShiftCountError: Cannot shift by negative bit count `{shift}`.",
                    code="E-CODA",
                    error_type="ValueError",
                    line=line,
                    offset_line=self._offset_line(line),
                )
            return (int(lhs) << shift) if op == "<<" else (int(lhs) >> shift)
        if op in ("/", "//", "%"):
            if rhs == 0:
                sig = "DivideByZero"
                self.triggered_legacy_sigs.add(sig)
                promoted, seen = self.sandbox.record_legacy_error(sig, self.source_name)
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
            if op == "/":
                return lhs / rhs
            if op == "//":
                return int(lhs // rhs)
            return lhs % rhs
        return lhs

    def _split_top_level(self, s: str, op: str, rightmost: bool = False) -> tuple[str, str] | None:
        if self.blahaj_jit or self.o3_enabled:
            cache_key = (s, op, rightmost)
            if cache_key in self._split_cache:
                return self._split_cache[cache_key]
        res = self._split_top_level_uncached(s, op, rightmost=rightmost)
        if self.blahaj_jit or self.o3_enabled:
            self._split_cache[(s, op, rightmost)] = res
        return res

    @staticmethod
    def _is_escaped(s: str, idx: int) -> bool:
        backslashes = 0
        j = idx - 1
        while j >= 0 and s[j] == "\\":
            backslashes += 1
            j -= 1
        return (backslashes % 2) == 1

    @staticmethod
    def _split_top_level_uncached(s: str, op: str, rightmost: bool = False) -> tuple[str, str] | None:
        in_quote: str | None = None
        depth = 0
        positions: list[int] = []
        i = 0
        n = len(s)
        op_len = len(op)
        while i <= n - op_len:
            ch = s[i]
            if in_quote:
                if ch == in_quote and not ASlashRuntime._is_escaped(s, i):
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
                prev_ch = s[i - 1] if i > 0 else ""
                next_ch = s[i + op_len] if i + op_len < n else ""
                if op == "=" and (prev_ch in ("!", "<", ">", "=") or next_ch == "="):
                    i += 1
                    continue
                if op == "<" and (prev_ch == "<" or next_ch in ("<", "=")):
                    i += 1
                    continue
                if op == ">" and (prev_ch == ">" or next_ch in (">", "=")):
                    i += 1
                    continue
                if op == "*" and (prev_ch == "*" or next_ch == "*"):
                    i += 1
                    continue
                if op == "&" and (prev_ch == "&" or next_ch == "&"):
                    i += 1
                    continue
                if op == "|" and (prev_ch == "|" or next_ch == "|"):
                    i += 1
                    continue
                if op == "/" and (prev_ch == "/" or next_ch == "/"):
                    i += 1
                    continue
                if op == "-":
                    j = i - 1
                    while j >= 0 and s[j].isspace():
                        j -= 1
                    if j < 0 or s[j] in "(,[=<>!+-*/%&|^~":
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
                if ch == in_quote and not ASlashRuntime._is_escaped(s, i):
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

    def _assign_value(
        self,
        name: str,
        op: str,
        val: Any,
        stmt: Stmt,
        *,
        declared_type: str = "any",
        is_decl: bool = False,
    ) -> None:
        frame = self._current_frame()
        pinned = "pinned" in stmt.annotations

        if op == "===":
            val = self.rng.choice([42, "probably_fine", 0.5, POLITE_NULL, 9, True])
            self.result.logs.append(
                f"[RANDOM-ASSIGN] Line {stmt.line}: `===` assigned chaotic value `{self._format_val(val)}` to `{name}`."
            )
        elif op == "====":
            # All-Hands Alignment Assignment: sync EVERY mutable variable in current frame to `val`!
            synced = 0
            for k, slot in frame.items():
                if k in ("true", "false", "null"):
                    continue
                if not slot.frozen or stmt.terminator == "!!!":
                    slot.value = val
                    synced += 1
            if name not in frame:
                frame[name] = MemorySlot(
                    value=val,
                    declared_type=declared_type,
                    scope_depth=stmt.scope_depth,
                    pinned=pinned,
                    created_tick=self.result.ticks,
                )
                synced += 1
            self.result.logs.append(
                f"[ALIGN] All-Hands Alignment (`====`) complete on line {stmt.line}: "
                f"synchronized {synced} variable(s) across scope to `{self._format_val(val)}`."
            )
            return

        target_slot = frame.get(name) if is_decl else self._find_slot(name)
        if target_slot is not None and target_slot.frozen:
            if stmt.terminator == "!!!":
                self.result.audit_score += 25
                target_slot.value = val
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

        if target_slot is not None and not is_decl:
            target_slot.value = val
        else:
            frame[name] = MemorySlot(
                value=val,
                declared_type=declared_type,
                scope_depth=stmt.scope_depth,
                pinned=pinned,
                created_tick=self.result.ticks,
            )

    def _import_local_module(self, raw_pkg: str, line: int) -> None:
        cleaned = raw_pkg.strip().strip('"').strip("'")
        mod_path = (self.source_dir / cleaned).resolve()
        if not mod_path.exists():
            raise ASlashRuntimeError(
                f"ModuleNotFoundError: Local module `{cleaned}` not found at {mod_path}.",
                code="E-OBLIVION",
                error_type="ModuleNotFoundError",
                line=line,
                offset_line=self._offset_line(line),
            )
        if mod_path in self.loaded_modules:
            return
        self.loaded_modules.add(mod_path)
        self.result.imported_files.append(str(mod_path))
        mod_source = mod_path.read_text(encoding="utf-8")
        mod_parsed = parse_source(mod_source, seed=self.seed, heisenbug=self.heisenbug)
        prev_dir = self.source_dir
        self.source_dir = mod_path.parent
        try:
            self._exec_block(mod_parsed.statements)
        finally:
            self.source_dir = prev_dir
        self.result.logs.append(f"[IMPORT-LOCAL] Loaded real A\\ module `{mod_path.name}`.")

    def _exec_block(self, stmts: list[Stmt]) -> None:
        for stmt in stmts:
            if self._returning and len(self.call_stack) == 1:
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
            cleaned = pkg.strip().strip('"').strip("'")
            if cleaned.endswith((".403", ".a\\")) or cleaned.startswith(("./", "../")):
                self._import_local_module(pkg, stmt.line)
                return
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
            elif "homo" in pkg:
                self.result.logs.append(
                    "[IMPORT] Loaded `@aslash/homo@v114mg` — Black Tea Arithmetic active. "
                    "24 years old, student. (Yarimasune!)"
                )
            elif pkg.lower() in ("undefined", "@aslash/undefined"):
                self.result.logs.append("[IMPORT] Imported `Undefined` for maximum search-engine ambiguity.")

            # Also genuinely load any installed `caffeine` `.403` module file from `.aslash_sandbox/packages/`!
            pkg_slug = cleaned.replace("/", "__")
            pkg_mod = self.sandbox.packages_dir / f"{pkg_slug}.403"
            if pkg_mod.exists() and pkg_mod.resolve() not in self.loaded_modules:
                self.loaded_modules.add(pkg_mod.resolve())
                pkg_parsed = parse_source(pkg_mod.read_text(encoding="utf-8"), seed=self.seed, heisenbug=self.heisenbug)
                self._exec_block(pkg_parsed.statements)
                self.result.logs.append(f"[CAFFEINE-LOAD] Executed installed sandbox module `{pkg_mod.name}`.")
            return

        if stmt.kind == "fn_def":
            fn = UserFunction(
                name=stmt.data["name"],
                params=list(stmt.data.get("params", [])),
                body=list(stmt.data.get("body", [])),
                return_type=str(stmt.data.get("return_type", "any")),
                defined_line=stmt.line,
            )
            self.functions[fn.name] = fn
            return

        if stmt.kind == "let_mut":
            val = self._eval_expr(stmt.data["expr"], stmt.scope_depth, stmt.line)
            self._assign_value(
                stmt.data["name"],
                stmt.data["op"],
                val,
                stmt,
                declared_type=stmt.data.get("declared_type", "any"),
                is_decl=True,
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

        if stmt.kind == "index_assign":
            arr_val = self._lookup(stmt.data["name"], stmt.scope_depth, stmt.line)
            idx_val = self._eval_expr(stmt.data["index_expr"], stmt.scope_depth, stmt.line)
            rhs_val = self._eval_expr(stmt.data["expr"], stmt.scope_depth, stmt.line)
            if isinstance(arr_val, list):
                pos = float(idx_val) - self.index_base
                if 0 <= pos <= len(arr_val) - 1 and abs(pos - round(pos)) < 1e-9:
                    arr_val[round(pos)] = rhs_val
                else:
                    self.result.logs.append(
                        f"[INDEX-ASSIGN] Line {stmt.line}: Ignored non-aligned/OOB write at index `{idx_val}`."
                    )
            return

        if stmt.kind == "expr_stmt":
            self._eval_expr(stmt.data["expr"], stmt.scope_depth, stmt.line)
            return

        if stmt.kind in ("rebrand", "transition"):
            old_name = stmt.data["old"]
            new_name = stmt.data["new"]
            frame = self._current_frame()
            if old_name not in frame:
                old_val: Any = POLITE_NULL
                old_depth = stmt.scope_depth
            else:
                old_slot = frame.pop(old_name)
                old_val = old_slot.value
                old_depth = old_slot.scope_depth
            frame[new_name] = MemorySlot(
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
            formatted = self._format_val(val)
            self.result.stdout.append(formatted)
            if self.on_print is not None:
                self.on_print(formatted)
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
            self._current_frame().pop(var_name, None)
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
            ret_val = self._eval_expr(stmt.data["expr"], stmt.scope_depth, stmt.line)
            if len(self.call_stack) > 1:
                raise _ReturnSignal(ret_val)
            self.result.return_value = ret_val
            self._returning = True
            return

        if stmt.kind == "break":
            raise _BreakSignal()

        if stmt.kind == "continue":
            raise _ContinueSignal()

        if stmt.kind == "if":
            cond_val = self._eval_expr(stmt.data["cond"], stmt.scope_depth, stmt.line)
            if isinstance(cond_val, LaterValue):
                self.later_branches.append((stmt.line, cond_val, list(stmt.data["body"])))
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
                if guard > 10000:
                    raise ASlashRuntimeError(
                        "Infinite loop stalled in Fermata! Terminated after 10000 iterations.",
                        code="E-FERMATA",
                        error_type="FermataLoopError",
                        line=stmt.line,
                        offset_line=self._offset_line(stmt.line),
                    )
                try:
                    self._exec_block(stmt.data["body"])
                except _BreakSignal:
                    break
                except _ContinueSignal:
                    continue
                if self._returning and len(self.call_stack) == 1:
                    break
            return

        if stmt.kind == "for":
            iterable = self._eval_expr(stmt.data["iterable"], stmt.scope_depth, stmt.line)
            items = list(iterable) if isinstance(iterable, (list, str)) else []
            loop_var = stmt.data["var"]
            frame = self._current_frame()
            for item in items:
                frame[loop_var] = MemorySlot(
                    value=item,
                    declared_type="any",
                    scope_depth=stmt.scope_depth,
                    pinned=True,
                    created_tick=self.result.ticks,
                )
                try:
                    self._exec_block(stmt.data["body"])
                except _BreakSignal:
                    break
                except _ContinueSignal:
                    continue
                if self._returning and len(self.call_stack) == 1:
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

    def run_statement_live(self, stmt: Stmt) -> tuple[list[str], list[str], list[str]]:
        """Execute a single statement in an active REPL session and return incremental output/logs/errors."""
        out_start = len(self.result.stdout)
        log_start = len(self.result.logs)
        err_start = len(self.result.errors)
        try:
            self._exec_stmt(stmt)
        except ASlashRuntimeError as exc:
            self.result.errors.append(str(exc))
        except (_BreakSignal, _ContinueSignal):
            self.result.errors.append("[E-FERMATA] `break`/`continue` used outside a loop.")
        return (
            self.result.stdout[out_start:],
            self.result.logs[log_start:],
            self.result.errors[err_start:],
        )

    def run(self, parsed: ParseResult) -> ExecutionResult:
        t0 = time.perf_counter()
        try:
            self._exec_block(parsed.statements)
        except ASlashRuntimeError as exc:
            if self.cirno_mode:
                self.result.errors.append(f"{exc}\n  Pichuun! Completely battered and bruised. (⑨)")
            else:
                prefix = "[BLACKENED-RUNTIME] " if self.dark_mode else ""
                err_msg = f"{prefix}{exc}"
                if self.highspec_mode:
                    err_msg += (
                        "\n  [HIGH-SPEC] Hmph! I am high-spec, after all! "
                        "That error was clearly a user-side hardware limitation!"
                    )
                self.result.errors.append(err_msg)

        # Resolve `later` quantum booleans right before shutdown & retroactively run flipped branches!
        for lv in self.later_values:
            lv.resolved = self.rng.choice([True, False])
            resolved_str = "true" if lv.resolved else "false"
            self.result.logs.append(
                f"[QUANTUM-EXIT] `{lv.label}` finally decided right before exit -> `{resolved_str}`."
            )
        for br_line, lv, br_body in self.later_branches:
            if lv.resolved is True:
                self.result.logs.append(
                    f"[QUANTUM-RETROACTIVE] Line {br_line}: `{lv.label}` collapsed to `true` — "
                    "retroactively executing skipped `if` branch at shutdown!"
                )
                self._returning = False
                try:
                    self._exec_block(br_body)
                except ASlashRuntimeError as exc:
                    self.result.errors.append(str(exc))

        # Execute deferred `...` statements LIFO AFTER return/exit!
        if self.deferred_stmts:
            self._returning = False
            for d_stmt in reversed(self.deferred_stmts):
                try:
                    self._exec_stmt(d_stmt, from_deferred=True)
                except ASlashRuntimeError as exc:
                    self.result.errors.append(str(exc))

        # Legacy 1.8.9 BreakingChangeError: fixing a promoted Stable API bug breaks backwards compatibility!
        if not self.result.errors and (self.source_name or self.legacy189_mode):
            expected_bugs = self.sandbox.get_promoted_bugs_for_file(self.source_name)
            fixed_bugs = [sig for sig in expected_bugs if sig not in self.triggered_legacy_sigs]
            if fixed_bugs and (self.source_name or self.legacy189_mode):
                # Only trigger when file explicitly owns a promoted bug (or in explicit legacy189 mode)
                st_bugs = self.sandbox.load_state().get("legacy_errors", {})
                owned_fixed = [
                    sig
                    for sig in fixed_bugs
                    if self.legacy189_mode
                    or (self.source_name and self.source_name in st_bugs.get(sig, {}).get("files", []))
                ]
                if owned_fixed:
                    sigs_str = ", ".join(owned_fixed)
                    self.result.errors.append(
                        f"[E-OBLIVION] BreakingChangeError: You fixed promoted Legacy 1.8.9 Stable API bug(s) "
                        f"({sigs_str})! Downstream users depended on that crash. "
                        "Please re-introduce the bug or run `aslash --reset-sandbox`."
                    )

        self.result.elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 3)
        self.result.variables = {
            k: self._format_val(slot.value) for k, slot in self.slots.items() if k not in ("true", "false", "null")
        }
        return self.result
