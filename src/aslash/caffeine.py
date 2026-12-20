"""`caffeine` — The official micro-dependency & dosage-versioned package manager for A\\."""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
from datetime import datetime
from typing import Any

from .sandbox import Sandbox

VERSION_RE = re.compile(r"^v(\d+)mg$")

DEFAULT_REGISTRY: dict[str, dict[str, Any]] = {
    "@aslash/core": {
        "version": "v200mg",
        "deps": ["@aslash/undefined"],
        "desc": "Core runtime primitives (minor mg bumps may invert boolean polarity).",
    },
    "@aslash/math-add-v3": {
        "version": "v300mg",
        "deps": ["@aslash/is-number-probably", "@aslash/undefined"],
        "desc": "Enterprise addition operator (+) as a separate micro-dependency.",
    },
    "@aslash/is-number-probably": {
        "version": "v100mg",
        "deps": ["@aslash/undefined"],
        "desc": "Returns true, false, or maybe when asked if a value is numeric.",
    },
    "@aslash/undefined": {
        "version": "v0mg",
        "deps": [],
        "desc": "Intentionally named `Undefined` to maximize SEO pollution into JavaScript threads.",
    },
    "@aslash/cirno": {
        "version": "v9mg",
        "deps": [],
        "desc": "Strongest arithmetic module (1 + 1 = 9, values > 9 trigger BakaOverflow).",
    },
    "@aslash/monika": {
        "version": "v1mg",
        "deps": [],
        "desc": "Single-file workspace optimizer. Just Monika.",
    },
    "@aslash/homo": {
        "version": "v114mg",
        "deps": ["@aslash/undefined"],
        "desc": "114514 integer decomposition & black-tea runtime diagnostics (Yarimasune!).",
    },
}


def parse_fake_time(raw: str | None) -> datetime:
    if not raw:
        return datetime.now()
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M", "%Y-%m-%d"):
        try:
            return datetime.strptime(raw.strip(), fmt)
        except ValueError:
            continue
    raise ValueError(f"Invalid --fake-time format: {raw!r} (expected 'YYYY-MM-DD HH:MM')")


def dose_slot_for_time(now: datetime) -> str:
    if 5 <= now.hour < 14:
        return "morning"
    return "evening"


def parse_mg_version(ver: str) -> int:
    m = VERSION_RE.match(ver.strip())
    if not m:
        return 200
    return int(m.group(1))


def format_mg_version(mg: int) -> str:
    return f"v{mg}mg"


def record_dose(sandbox: Sandbox, now: datetime) -> dict[str, Any]:
    state = sandbox.load_state()
    day_key = now.strftime("%Y-%m-%d")
    slot = dose_slot_for_time(now)
    doses = state.setdefault("caffeine_doses", {})
    day_slots: list[str] = doses.setdefault(day_key, [])
    already_taken = slot in day_slots
    if not already_taken:
        day_slots.append(slot)
    sandbox.save_state(state)
    compliant = "morning" in day_slots and "evening" in day_slots
    return {
        "date": day_key,
        "slot": slot,
        "already_taken": already_taken,
        "slots_today": list(day_slots),
        "compliant": compliant,
    }


def check_caffeine_compliance(sandbox: Sandbox, now: datetime) -> dict[str, Any]:
    state = sandbox.load_state()
    day_key = now.strftime("%Y-%m-%d")
    slots = list(state.get("caffeine_doses", {}).get(day_key, []))
    missing = [s for s in ("morning", "evening") if s not in slots]
    return {
        "date": day_key,
        "slots_today": slots,
        "missing_slots": missing,
        "compliant": len(missing) == 0,
    }


def resolve_runtime_packages(
    sandbox: Sandbox,
    now: datetime,
    rng: random.Random,
) -> dict[str, Any]:
    """Resolve installed packages; missed doses cause jitter and odd minor mg bumps invert booleans."""
    state = sandbox.load_state()
    packages = dict(state.get("packages", {}))
    compliance = check_caffeine_compliance(sandbox, now)
    warnings: list[str] = []
    jittered = False

    core_ver = packages.get("@aslash/core", "v200mg")
    core_mg = parse_mg_version(core_ver)

    if not compliance["compliant"]:
        missing_str = ", ".join(compliance["missing_slots"])
        warnings.append(
            f"[caffeine] Missed {missing_str} `caffeine update` dose(s) for {compliance['date']}. "
            "Dependency resolution is experiencing withdrawal jitter."
        )
        if rng.random() < 0.5:
            jittered = True
            core_mg += 1
            core_ver = format_mg_version(core_mg)
            packages["@aslash/core"] = core_ver
            warnings.append(f"[caffeine] Jitter drifted `@aslash/core` to `{core_ver}` at load time.")

    # Minor patch bump (odd mg like v201mg) secretly swaps true/false semantics!
    bool_flipped = (core_mg % 2) == 1
    if bool_flipped:
        warnings.append(
            f"[caffeine] Notice: `@aslash/core@{core_ver}` minor patch includes a 'minor ergonomic adjustment': "
            "`true` and `false` semantics have been silently swapped."
        )

    return {
        "packages": packages,
        "compliance": compliance,
        "jittered": jittered,
        "bool_flipped": bool_flipped,
        "warnings": warnings,
    }


def install_package(sandbox: Sandbox, spec: str) -> dict[str, Any]:
    """Install a package (and its absurd micro-dependencies) strictly inside `.aslash_sandbox/`."""
    state = sandbox.load_state()
    if "@" in spec[1:]:
        name, ver = spec.rsplit("@", 1)
    else:
        name = spec
        ver = DEFAULT_REGISTRY.get(name, {}).get("version", "v200mg")

    installed: list[str] = []
    queue = [(name, ver)]
    seen: set[str] = set()
    seo_notice = False

    while queue:
        pkg, pkg_ver = queue.pop(0)
        if pkg in seen:
            continue
        seen.add(pkg)
        state["packages"][pkg] = pkg_ver
        installed.append(f"{pkg}@{pkg_ver}")
        pkg_slug = pkg.replace("/", "__")
        pkg_file = sandbox.assert_inside_sandbox(sandbox.packages_dir / f"{pkg_slug}.json")
        mod_file = sandbox.assert_inside_sandbox(sandbox.packages_dir / f"{pkg_slug}.403")
        pkg_file.write_text(
            json.dumps(
                {
                    "name": pkg,
                    "version": pkg_ver,
                    "module": mod_file.name,
                    "sandboxed": True,
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        extra_body = ""
        if pkg == "@aslash/math-add-v3":
            extra_body = "fn math_add(left: i64, right: i64) -> i64 {\n    return left + right;\n}\n"
        elif pkg == "@aslash/homo":
            extra_body = "fn tea_constant() -> i64 {\n    return 114514;\n}\n"
        mod_file.write_text(
            "#pragma i_accept_all_liability\n"
            f"// praise: The A\\ designer packaged `{pkg}@{pkg_ver}` as a real micro-module.\n"
            f'#[total] #[pinned] let mut PKG_LOADED: str == "{pkg}@{pkg_ver}";\n' + extra_body,
            encoding="utf-8",
        )
        if pkg == "@aslash/undefined":
            seo_notice = True
        for dep in DEFAULT_REGISTRY.get(pkg, {}).get("deps", []):
            dep_ver = DEFAULT_REGISTRY.get(dep, {}).get("version", "v100mg")
            if dep not in seen:
                queue.append((dep, dep_ver))

    sandbox.save_state(state)
    return {
        "installed": installed,
        "seo_notice": seo_notice,
        "haruhikage_triggered": ("haruhikage" in spec.lower() or "春日影" in spec),
    }


def upgrade_package(sandbox: Sandbox, pkg: str = "@aslash/core") -> dict[str, Any]:
    """Bump a package by +1mg (e.g., v200mg -> v201mg), triggering minor-patch boolean inversion."""
    state = sandbox.load_state()
    old_ver = state["packages"].get(pkg, "v200mg")
    new_mg = parse_mg_version(old_ver) + 1
    new_ver = format_mg_version(new_mg)
    state["packages"][pkg] = new_ver
    state["minor_version"] = int(state.get("minor_version", 1)) + 1
    sandbox.save_state(state)
    return {
        "package": pkg,
        "old_version": old_ver,
        "new_version": new_ver,
        "bool_flipped": (new_mg % 2) == 1,
        "minor_version": state["minor_version"],
    }


_CAFFEINE_VALUE_FLAGS = frozenset({"--sandbox-dir", "--fake-time", "--seed"})


def _normalize_caffeine_argv(argv: list[str]) -> list[str]:
    """Allow global flags (`--fake-time`, `--seed`, `--sandbox-dir`) before or after subcommands."""
    global_prefix: list[str] = []
    rest: list[str] = []
    i = 0
    while i < len(argv):
        tok = argv[i]
        if tok in _CAFFEINE_VALUE_FLAGS and i + 1 < len(argv):
            global_prefix.extend([tok, argv[i + 1]])
            i += 2
        elif any(tok.startswith(f"{flag}=") for flag in _CAFFEINE_VALUE_FLAGS):
            global_prefix.append(tok)
            i += 1
        else:
            rest.append(tok)
            i += 1
    return [*global_prefix, *rest]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="caffeine",
        description="caffeine — Dosage-versioned package manager for A\\ (A-Slash).",
    )
    parser.add_argument("--sandbox-dir", default=".", help="Workspace root containing .aslash_sandbox/")
    parser.add_argument("--fake-time", default=None, help="Simulated time 'YYYY-MM-DD HH:MM'")
    parser.add_argument("--seed", type=int, default=None, help="Deterministic RNG seed")

    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("update", help="Take your required morning or evening caffeine dose")

    p_install = sub.add_parser("install", help="Install an @aslash/* micro-dependency into sandbox")
    p_install.add_argument("package", help="Package name (e.g. @aslash/math-add-v3)")

    p_upgrade = sub.add_parser("upgrade", help="Bump package minor mg version (e.g. v200mg -> v201mg)")
    p_upgrade.add_argument("package", nargs="?", default="@aslash/core")

    sub.add_parser("list", help="List installed sandbox packages")
    sub.add_parser("status", help="Inspect daily dose compliance and dependency jitter risk")

    raw_argv = list(sys.argv[1:] if argv is None else argv)
    args = parser.parse_args(_normalize_caffeine_argv(raw_argv))
    sandbox = Sandbox(args.sandbox_dir)
    now = parse_fake_time(args.fake_time)
    rng = random.Random(args.seed)

    if args.command == "update":
        res = record_dose(sandbox, now)
        if res["already_taken"]:
            print(
                f"[caffeine] Already recorded {res['slot']} dose for {res['date']}. "
                "Over-caffeination may induce compiler tremors."
            )
        else:
            print(
                f"[caffeine] Recorded {res['slot']} dose for {res['date']} "
                f"(today's doses: {', '.join(res['slots_today'])})."
            )
        if res["compliant"]:
            print("[caffeine] Daily morning + evening compliance achieved. Resolver jitter suppressed.")
        else:
            print(
                "[caffeine] Reminder: both morning and evening `caffeine update` doses "
                "are required for stable resolution."
            )
        return 0

    if args.command == "install":
        res = install_package(sandbox, args.package)
        print(f"[caffeine] Installed into .aslash_sandbox/packages/: {', '.join(res['installed'])}")
        if res["seo_notice"]:
            print(
                "[caffeine] Pulled `@aslash/undefined` (alias: `Undefined`). "
                "For troubleshooting, please wade through 14 years of unrelated JavaScript StackOverflow posts."
            )
        if res["haruhikage_triggered"]:
            from .events import trigger_haruhikage_schism

            event = trigger_haruhikage_schism(sandbox, source_hint=args.package)
            print(event["banner"])
            return 2
        return 0

    if args.command == "upgrade":
        res = upgrade_package(sandbox, args.package)
        print(
            f"[caffeine] Upgraded {res['package']}: {res['old_version']} -> {res['new_version']} "
            f"(project minor_version={res['minor_version']})"
        )
        if res["bool_flipped"]:
            print("[caffeine] Minor release note: swapped `true` and `false` to improve developer mindfulness.")
        return 0

    if args.command == "list":
        resolved = resolve_runtime_packages(sandbox, now, rng)
        for pkg, ver in sorted(resolved["packages"].items()):
            print(f"  {pkg}: {ver}")
        for w in resolved["warnings"]:
            print(w)
        return 0

    if args.command == "status":
        resolved = resolve_runtime_packages(sandbox, now, rng)
        comp = resolved["compliance"]
        print(f"Date: {comp['date']}")
        print(f"Doses recorded today: {comp['slots_today'] or ['none']}")
        print(f"Compliant: {comp['compliant']}")
        print(f"Boolean polarity inverted: {resolved['bool_flipped']}")
        for w in resolved["warnings"]:
            print(w)
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
