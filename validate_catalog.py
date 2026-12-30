"""Validate a Meadow package-catalog.json without third-party dependencies."""
import argparse
import json
import re
from pathlib import Path


def validate(catalog):
    assert catalog.get("format") == "meadow-package-catalog", "Unsupported catalog format"
    assert type(catalog.get("version")) is int and catalog["version"] == 1, "Unsupported catalog version"
    packages = catalog.get("packages")
    assert isinstance(packages, list) and len(packages) <= 500, "Expected at most 500 packages"
    identities = set()
    flutter = catalog.get("flutterPackages", [])
    assert isinstance(flutter, list) and len(flutter) <= 500, "Expected at most 500 Flutter packages"
    for package, is_flutter in [(p, False) for p in packages] + [(p, True) for p in flutter]:
        assert isinstance(package, dict), "Invalid package entry"
        identity = package.get("packageId", "")
        assert re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,199}", identity), "Invalid packageId"
        assert identity not in identities, f"Duplicate package: {identity}"
        identities.add(identity)
        assert isinstance(package.get("title"), str) and package["title"].strip(), "Missing title"
        assert isinstance(package.get("description", ""), str), "Invalid description"
        assert type(package.get("version")) is int and package["version"] > 0, "Invalid version"
        assert re.fullmatch(r"[a-fA-F0-9]{64}", package.get("sha256", "")), "Invalid SHA-256"
        assert type(package.get("releaseAssetId")) is int and package["releaseAssetId"] > 0, "Invalid release asset ID"
        if is_flutter:
            assert package.get("target") == "flutter", "Invalid Flutter target"
            assert package.get("packageFormat") == "meadow-tea-party-workspace", "Unsupported Flutter package format"
            assert type(package.get("formatVersion")) is int and package["formatVersion"] == 1, "Unsupported Flutter format version"
            assert "minimumAppSchemaVersion" not in package, "Do not use legacy Android schema version"
        else:
            assert type(package.get("minimumAppSchemaVersion")) is int and package["minimumAppSchemaVersion"] > 0, "Invalid schema version"
    official = catalog.get("officialRepositories", [])
    assert isinstance(official, list) and len(official) <= 100, "Expected at most 100 official repositories"
    for repo in official:
        assert isinstance(repo, str) and re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo), "Invalid repository"
        assert all(part not in (".", "..") for part in repo.split("/")), "Invalid repository"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("catalog", type=Path)
    args = parser.parse_args()
    validate(json.loads(args.catalog.read_text(encoding="utf-8-sig")))
    print("Catalog valid")
