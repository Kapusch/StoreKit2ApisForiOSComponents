#!/usr/bin/env python3
"""Validate the durable contents and layout of a StoreKit2 NuGet package."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import sys
import zipfile


REQUIRED_PATHS = {
    "buildTransitive/Kapusch.StoreKit2.iOS.props",
    "buildTransitive/Kapusch.StoreKit2.iOS.targets",
    "kstorekit2.xcframework/Info.plist",
    "nuget-readme.md",
}


def validate(package_path: Path) -> None:
    if not package_path.is_file():
        raise ValueError(f"package does not exist: {package_path}")

    with zipfile.ZipFile(package_path) as package:
        names = set(package.namelist())

    missing = sorted(REQUIRED_PATHS - names)
    if missing:
        formatted = "\n".join(f"  - {item}" for item in missing)
        raise ValueError(f"missing required package paths:\n{formatted}")

    if "Info.plist" in names:
        raise ValueError("wrapper is flattened: found Info.plist at the package root")

    if not any(
        name.startswith("kstorekit2.xcframework/") and name.endswith(".a") for name in names
    ):
        raise ValueError("xcframework contains no static library")

    if not any(
        name.startswith("lib/net10.0-ios") and name.endswith("/Kapusch.StoreKit2.iOS.dll")
        for name in names
    ):
        raise ValueError("managed net10.0-ios assembly is missing")

    digest = hashlib.sha256(package_path.read_bytes()).hexdigest()
    print(f"OK: {package_path}")
    print(f"SHA256: {digest}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("package", type=Path, help="Path to the .nupkg to validate")
    args = parser.parse_args()

    try:
        validate(args.package)
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
