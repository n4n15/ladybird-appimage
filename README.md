# Ladybird AppImage mirror

Official x86_64 AppImage mirror for Ladybird. The binary is copied unchanged and checked against the official manifest:
https://download.ladybird.org/releases.json

The scheduled GitHub Actions workflow runs every six hours. It selects the newest Linux x86_64 AppImage, checks that the download URL uses HTTPS on download.ladybird.org, verifies the exact file size and SHA-256, then publishes the AppImage and checksum as a GitHub Release. It also updates PKGBUILD.

## Manual AppImage installation

Download the AppImage from https://github.com/n4n15/ladybird-appimage/releases/latest, then run:

    chmod +x ladybird-*-Linux-x86_64.AppImage
    ./ladybird-*-Linux-x86_64.AppImage

Arch-based systems may need the fuse2 runtime:

    sudo pacman -S fuse2

## PKGBUILD

From a checkout of this repository, build and install with:

    makepkg -si

This repository is not a Pacman binary repository. Adding this GitHub URL to pacman.conf will not make the package update with sudo pacman -Syu. That requires built packages, a Pacman repository database and package signing.

## Native Pacman package

The official Ladybird release manifest currently lists a native x86_64 Arch package and this repository configuration:
https://pacman.ladybird.org/ladybird.conf

For standard Pacman integration and updates, prefer the official repository and the current instructions on https://ladybird.org/download/. This project is specifically for users who want the AppImage.

## Verification

The workflow checks the downloaded bytes against the SHA-256 and size in Ladybird's public manifest. This confirms that the bytes match the upstream-published digest; it does not independently authenticate the manifest. Sigstore attestations are not currently verified.
