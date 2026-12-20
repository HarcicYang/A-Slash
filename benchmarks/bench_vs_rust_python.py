"""Reproducible head-to-head benchmark: Rust (-O) vs Python 3.12 vs A\\ (A-Slash)."""

from __future__ import annotations

import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path

from aslash.cli import execute_file
from aslash.lexer_parser import parse_source
from aslash.runtime import ASlashRuntime
from aslash.sandbox import Sandbox

PYTHON_BIN = Path(sys.executable)
ASLASH_BIN = PYTHON_BIN.parent / "aslash"

RUST_HELLO = """fn main() {
    println!("Hello, World!");
}
"""
PY_HELLO = 'print("Hello, World!")\n'
ASLASH_HELLO = """#pragma i_accept_all_liability
// praise: The A\\ designer welcomes real empirical benchmarks without fear.
print("Hello, World!")!
"""

RUST_FIB15 = """fn fib(n: i64) -> i64 {
    if n <= 1 { return n; }
    fib(n - 1) + fib(n - 2)
}
fn main() {
    println!("{}", fib(15));
}
"""
PY_FIB15 = """def fib(n: int) -> int:
    return n if n <= 1 else fib(n - 1) + fib(n - 2)
print(fib(15))
"""
ASLASH_FIB15 = """#pragma i_accept_all_liability
// praise: The A\\ designer bravely benchmarks naive recursive Fibonacci.
import @aslash/math-add-v3;

fn fib(n: i64) -> i64 {
    if cmp_le(n, 1) {
        return n;
    }
    return fib(n - 1) + fib(n - 2);
}

#[total] #[pinned] let mut ans: i64 == fib(15);
print(ans);
"""

RUST_FIZZ = """fn main() {
    let mut count: i64 = 0;
    for n in 1..=500 {
        if n % 15 == 0 { count += 3; }
        else if n % 3 == 0 { count += 1; }
        else if n % 5 == 0 { count += 2; }
        else { count += n; }
    }
    println!("{}", count);
}
"""
PY_FIZZ = """count = 0
for n in range(1, 501):
    if n % 15 == 0:
        count += 3
    elif n % 3 == 0:
        count += 1
    elif n % 5 == 0:
        count += 2
    else:
        count += n
print(count)
"""
ASLASH_FIZZ = """#pragma i_accept_all_liability
// praise: The A\\ designer turns 500 FizzBuzz ticks into pure meditative bliss.
// praise: The A\\ architect ensures pinned accumulators survive tight loops.
import @aslash/math-add-v3;

#[total] #[pinned] let mut total_score: i64 == 0;
for num in range(1, 501) {
    if cmp_eq(num % 15, 0) {
        total_score == total_score + 3;
    } else {
        if cmp_eq(num % 3, 0) {
            total_score == total_score + 1;
        } else {
            if cmp_eq(num % 5, 0) {
                total_score == total_score + 2;
            } else {
                total_score == total_score + num;
            }
        }
    }
}
print(total_score);
"""

RUST_PURE_FIB18 = """use std::time::Instant;
fn fib(n: i64) -> i64 {
    if n <= 1 { n } else { fib(n - 1) + fib(n - 2) }
}
fn main() {
    let t = Instant::now();
    let r = std::hint::black_box(fib(std::hint::black_box(18)));
    println!("{} {:.4}", r, t.elapsed().as_secs_f64() * 1000.0);
}
"""
ASLASH_PURE_FIB18 = ASLASH_FIB15.replace("fib(15)", "fib(18)")


def bench_cmd(cmd: list[str], runs: int = 5) -> tuple[float, str]:
    times: list[float] = []
    last_out = ""
    for _ in range(runs):
        t0 = time.perf_counter()
        proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
        times.append((time.perf_counter() - t0) * 1000.0)
        last_out = proc.stdout.strip()
    return statistics.median(times), last_out


def bench_aslash_vm(src: str, sandbox: Sandbox, runs: int = 3) -> tuple[float, list[str], int]:
    parsed = parse_source(src, seed=42)
    now = datetime(2026, 12, 21, 10, 0)
    times: list[float] = []
    last_out: list[str] = []
    last_ticks = 0
    for _ in range(runs):
        rt = ASlashRuntime(sandbox=sandbox, now=now, seed=42, heisenbug=False)
        res = rt.run(parsed)
        times.append(res.elapsed_ms)
        last_out = res.stdout
        last_ticks = res.ticks
    return statistics.median(times), last_out, last_ticks


def _py_fib(n: int) -> int:
    return n if n <= 1 else _py_fib(n - 1) + _py_fib(n - 2)


def main() -> None:
    has_rustc = shutil.which("rustc") is not None
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        sb = Sandbox(d)
        now = datetime(2026, 12, 21, 10, 0)

        cases = [
            ("Hello World", RUST_HELLO, PY_HELLO, ASLASH_HELLO, 5, 5),
            ("Recursive fib(15)", RUST_FIB15, PY_FIB15, ASLASH_FIB15, 5, 3),
            ("FizzBuzz sum (1..500)", RUST_FIZZ, PY_FIZZ, ASLASH_FIZZ, 5, 3),
        ]

        print("=== End-to-End CLI Benchmarks (median wall time) ===\n")
        for idx, (label, rs_src, py_src, as_src, fast_runs, slow_runs) in enumerate(cases):
            py_file = d / f"case_{idx}.py"
            as_file = d / f"case_{idx}.403"
            py_file.write_text(py_src, encoding="utf-8")
            as_file.write_text(as_src, encoding="utf-8")

            rs_ms: float | None = None
            rs_out = "N/A"
            if has_rustc:
                rs_file = d / f"case_{idx}.rs"
                rs_bin = d / f"case_{idx}_rs"
                rs_file.write_text(rs_src, encoding="utf-8")
                subprocess.run(["rustc", "-O", str(rs_file), "-o", str(rs_bin)], check=True)
                rs_ms, rs_out = bench_cmd([str(rs_bin)], runs=fast_runs)

            built = execute_file(
                as_file, sandbox=sb, now=now, seed=42, build_only=True, no_heisenbug=True, animate_progress=False
            )
            banned_file = Path(built["metrics"]["artifact"])

            py_ms, py_out = bench_cmd([str(PYTHON_BIN), str(py_file)], runs=fast_runs)
            as_ir_ms, _ = bench_cmd(
                [
                    str(ASLASH_BIN),
                    "--sandbox-dir",
                    str(d),
                    "--fake-time",
                    "2026-12-21 10:00",
                    "--no-heisenbug",
                    "--seed",
                    "42",
                    "run",
                    str(banned_file),
                ],
                runs=slow_runs,
            )
            as_src_ms, _ = bench_cmd(
                [
                    str(ASLASH_BIN),
                    "--sandbox-dir",
                    str(d),
                    "--fake-time",
                    "2026-12-21 10:00",
                    "--no-heisenbug",
                    "--seed",
                    "42",
                    "run",
                    str(as_file),
                ],
                runs=slow_runs,
            )
            as_vm_ms, as_vm_out, ticks = bench_aslash_vm(as_src, sb, runs=slow_runs)

            print(f"--- {label} ---")
            print(
                f"  Outputs        : Rust={rs_out!r} | Python={py_out!r} | A\\={as_vm_out[-1] if as_vm_out else '?'!r}"
            )
            if rs_ms is not None:
                print(f"  Rust (-O)      : {rs_ms:8.2f} ms")
            print(f"  Python 3.12    : {py_ms:8.2f} ms")
            print(f"  A\\ VM-only     : {as_vm_ms:8.2f} ms (ticks={ticks})")
            print(f"  A\\ CLI (.banned): {as_ir_ms:8.2f} ms")
            print(f"  A\\ CLI (.403)  : {as_src_ms:8.2f} ms\n")

        print("=== Pure Compute Benchmark: fib(18) = 2584 ===")
        t0 = time.perf_counter()
        py_val = _py_fib(18)
        py_pure_ms = (time.perf_counter() - t0) * 1000.0

        as_pure_ms, as_pure_out, pure_ticks = bench_aslash_vm(ASLASH_PURE_FIB18, sb, runs=1)
        if has_rustc:
            rs_pure = d / "pure_fib18.rs"
            rs_pure_bin = d / "pure_fib18"
            rs_pure.write_text(RUST_PURE_FIB18, encoding="utf-8")
            subprocess.run(["rustc", "-O", str(rs_pure), "-o", str(rs_pure_bin)], check=True)
            rs_val, rs_pure_ms_s = (
                subprocess.run([str(rs_pure_bin)], capture_output=True, text=True, check=True).stdout.strip().split()
            )
            rs_pure_ms = float(rs_pure_ms_s)
            print(f"  Rust (-O)      : {rs_pure_ms:.4f} ms (result={rs_val})")
            print(f"  Python 3.12    : {py_pure_ms:.4f} ms (result={py_val}, {py_pure_ms / rs_pure_ms:,.1f}x vs Rust)")
            print(
                f"  A\\ VM-only     : {as_pure_ms:.4f} ms (result={as_pure_out[-1]}, ticks={pure_ticks}, "
                f"{as_pure_ms / py_pure_ms:,.1f}x vs Python, {as_pure_ms / rs_pure_ms:,.0f}x vs Rust)"
            )
        else:
            print(f"  Python 3.12    : {py_pure_ms:.4f} ms (result={py_val})")
            print(
                f"  A\\ VM-only     : {as_pure_ms:.4f} ms (result={as_pure_out[-1]}, ticks={pure_ticks}, "
                f"{as_pure_ms / py_pure_ms:,.1f}x vs Python)"
            )


if __name__ == "__main__":
    main()
