#!/usr/bin/env python3
"""Mirror the latest official Ladybird x86_64 AppImage after SHA-256 verification."""
import argparse
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

MANIFEST_URL = "https://download.ladybird.org/releases.json"
ALLOWED_HOST = "download.ladybird.org"
ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
VERSION_RE = re.compile(r"^\d+(?:\.\d+){2}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def get_manifest():
    request = urllib.request.Request(
        MANIFEST_URL, headers={"User-Agent": "ladybird-appimage-mirror/1.0"}
    )
    try:
        with urllib.request.urlopen(request, timeout=45) as response:
            data = json.load(response)
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        fail(f"cannot fetch or parse official manifest: {exc}")
    if not isinstance(data, dict) or data.get("format") != 1:
        fail("unsupported or malformed manifest format")
    if not isinstance(data.get("releases"), list):
        fail("manifest has no releases array")
    return data


def select_asset(manifest):
    candidates = []
    for release in manifest["releases"]:
        if not isinstance(release, dict):
            continue
        version = release.get("version")
        if not isinstance(version, str) or not VERSION_RE.fullmatch(version):
            continue
        for asset in release.get("downloads", []):
            if (isinstance(asset, dict)
                    and asset.get("platform") == "Linux"
                    and asset.get("architecture") == "x86_64"
                    and isinstance(asset.get("name"), str)
                    and asset["name"].endswith(".AppImage")):
                candidates.append((tuple(map(int, version.split("."))), version, asset))
    if not candidates:
        fail("no Linux x86_64 AppImage found in the official manifest")

    candidates.sort(key=lambda item: item[0], reverse=True)
    _, version, asset = candidates[0]
    filename = f"ladybird-{version}-Linux-x86_64.AppImage"
    if asset.get("name") != filename:
        fail(f"unexpected AppImage filename: {asset.get('name')!r}")

    parsed = urllib.parse.urlparse(asset.get("url", ""))
    if (parsed.scheme != "https" or parsed.hostname != ALLOWED_HOST
            or parsed.username or parsed.password or parsed.query or parsed.fragment):
        fail("AppImage URL must be HTTPS on the official download host")

    digest = asset.get("sha256")
    size = asset.get("size")
    if not isinstance(digest, str) or not SHA256_RE.fullmatch(digest):
        fail("invalid SHA-256 in upstream manifest")
    if not isinstance(size, int) or size <= 0:
        fail("invalid file size in upstream manifest")
    return version, {"name": filename, "url": asset["url"],
                     "sha256": digest, "size": size}


def update_pkgbuild(version, digest):
    path = ROOT / "PKGBUILD"
    content = path.read_text(encoding="utf-8")
    content, n_version = re.subn(r"(?m)^pkgver=.*$", f"pkgver={version}", content)
    content, n_hash = re.subn(
        r"(?m)^sha256sums=\('[0-9a-f]{64}'\)$",
        f"sha256sums=('{digest}')", content
    )
    if n_version != 1 or n_hash != 1:
        fail("PKGBUILD must contain exactly one pkgver and one sha256sums line")
    path.write_text(content, encoding="utf-8")


def download(asset):
    DIST.mkdir(parents=True, exist_ok=True)
    destination = DIST / asset["name"]
    temporary = destination.with_suffix(destination.suffix + ".part")
    digest = hashlib.sha256()
    total = 0
    request = urllib.request.Request(
        asset["url"], headers={"User-Agent": "ladybird-appimage-mirror/1.0"}
    )
    try:
        with urllib.request.urlopen(request, timeout=90) as response, temporary.open("wb") as out:
            final = urllib.parse.urlparse(response.geturl())
            if response.status != 200 or final.scheme != "https" or final.hostname != ALLOWED_HOST:
                fail("unexpected HTTP response or redirect host")
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                out.write(chunk)
                digest.update(chunk)
                total += len(chunk)
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        temporary.unlink(missing_ok=True)
        fail(f"download failed: {exc}")

    if total != asset["size"] or digest.hexdigest() != asset["sha256"]:
        temporary.unlink(missing_ok=True)
        fail("download size or SHA-256 does not match the official manifest")
    temporary.replace(destination)
    destination.chmod(0o755)
    (DIST / "SHA256SUMS").write_text(
        f"{asset['sha256']}  {asset['name']}\n", encoding="utf-8"
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--expected-version")
    parser.add_argument("--expected-sha256")
    args = parser.parse_args()
    manifest = get_manifest()
    version, asset = select_asset(manifest)
    if args.expected_version and version != args.expected_version:
        fail("upstream latest version changed between workflow steps; retry the workflow")
    if args.expected_sha256 and asset["sha256"] != args.expected_sha256:
        fail("upstream SHA-256 changed between workflow steps; retry the workflow")
    update_pkgbuild(version, asset["sha256"])

    DIST.mkdir(parents=True, exist_ok=True)
    (DIST / "UPSTREAM-MANIFEST.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as handle:
            handle.write(f"version={version}\n")
            handle.write(f"filename={asset['name']}\n")
            handle.write(f"sha256={asset['sha256']}\n")

    print(f"Selected Ladybird {version}: {asset['name']}")
    print(f"Expected size: {asset['size']} bytes")
    print(f"Expected SHA-256: {asset['sha256']}")
    if args.download:
        download(asset)
        print(f"Verified AppImage saved in {DIST}")


if __name__ == "__main__":
    main()
