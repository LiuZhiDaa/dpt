#!/usr/bin/env python3
import argparse
import os
import shlex
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
GRADLEW = ROOT / "gradlew"
DPT_JAR = ROOT / "executable" / "dpt.jar"
SHELL_FILES_DIR = ROOT / "executable" / "shell-files"


def run(cmd: list[str]) -> None:
    print(f"\n$ {' '.join(shlex.quote(x) for x in cmd)}")
    subprocess.run(cmd, cwd=ROOT, check=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build and protect APK with safe defaults (Compose-compatible)."
    )
    parser.add_argument("apk", help="Path to source APK")
    parser.add_argument(
        "-o",
        "--output",
        help="Output path (directory or full apk file path), passed to dpt -o",
    )
    parser.add_argument(
        "-r",
        "--rules-file",
        help="Optional rules file, passed to dpt -r",
    )
    parser.add_argument(
        "-c",
        "--protect-config",
        help="Optional protect config json, passed to dpt -c",
    )
    parser.add_argument(
        "-e",
        "--exclude-abi",
        help="Optional ABI list, e.g. x86,x86_64, passed to dpt -e",
    )
    parser.add_argument(
        "--skip-build",
        action="store_true",
        help="Skip Gradle build step and use current executable/dpt.jar directly",
    )
    parser.add_argument(
        "--full-build",
        action="store_true",
        help="Force full rebuild (:shell:assembleRelease :dpt:assemble)",
    )
    parser.add_argument(
        "--no-keep",
        action="store_true",
        help="Disable -K (not recommended for Compose apps)",
    )
    parser.add_argument(
        "--smaller",
        action="store_true",
        help="Pass -S to dpt",
    )
    parser.add_argument(
        "--no-sign",
        action="store_true",
        help="Pass -x to dpt",
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Pass --debug to dpt",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    apk_path = Path(args.apk).expanduser().resolve()

    if not apk_path.exists():
        print(f"[ERROR] APK not found: {apk_path}")
        return 2

    print("[1/3] Prepare build artifacts")
    if not args.skip_build:
        need_full_build = args.full_build or (not SHELL_FILES_DIR.exists())
        if need_full_build:
            run(["bash", str(GRADLEW), ":shell:assembleRelease", ":dpt:assemble", "--no-daemon"])
        else:
            run(["bash", str(GRADLEW), ":dpt:assemble", "--no-daemon"])

    if not DPT_JAR.exists():
        print(f"[ERROR] dpt.jar not found: {DPT_JAR}")
        return 3

    print("[2/3] Run dpt protection")
    cmd = ["java", "-jar", str(DPT_JAR), "-f", str(apk_path)]
    if not args.no_keep:
        cmd.append("-K")
    if args.output:
        cmd.extend(["-o", str(Path(args.output).expanduser())])
    if args.rules_file:
        cmd.extend(["-r", str(Path(args.rules_file).expanduser())])
    if args.protect_config:
        cmd.extend(["-c", str(Path(args.protect_config).expanduser())])
    if args.exclude_abi:
        cmd.extend(["-e", args.exclude_abi])
    if args.smaller:
        cmd.append("-S")
    if args.no_sign:
        cmd.append("-x")
    if args.debug:
        cmd.append("--debug")

    run(cmd)

    print("[3/3] Done")
    if args.output:
        print(f"Output target: {args.output}")
    else:
        guessed = ROOT / f"{apk_path.stem}_signed{apk_path.suffix}"
        print(f"Likely output: {guessed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
