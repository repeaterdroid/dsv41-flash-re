#!/usr/bin/env bash
set -euo pipefail

# Download & SHA256-verify DeepSeek-V4.1-Flash-1017-RE adapter bundles from GitHub Releases.
# Usage:
#   bash scripts/download_weights.sh [bf16fold|full|all] [out_dir] [tag]
#
# Modes:
#   bf16fold (default) — ~445 MB primary zero-overhead single-pass BF16-folded bundle (core_p0 + coda + loop.json)
#   full               — ~819 MB complete Pass-0-Untied v2 bundle (core_p0 + core + coda + entry.safetensors + loop.json)
#   all                — download and verify both bundles

MODE="${1:-bf16fold}"
OUT_DIR="${2:-./downloaded_weights}"
TAG="${3:-v1.0-1017-re}"
BASE_URL="https://github.com/repeaterdroid/dsv41-flash-re/releases/download/${TAG}"

case "${MODE}" in
    bf16fold)
        PKGS=("dsv41-1017-re-bf16fold.tar.gz")
        PREFIX_REGEX='^(dsv41-1017-re-bf16fold\.tar\.gz|dsv41-1017-re-bf16fold/)'
        ;;
    full)
        PKGS=("dsv41-1017-re-full.tar.gz")
        PREFIX_REGEX='^(dsv41-1017-re-full\.tar\.gz|dsv41-1017-re-full/)'
        ;;
    all)
        PKGS=("dsv41-1017-re-bf16fold.tar.gz" "dsv41-1017-re-full.tar.gz")
        PREFIX_REGEX='.'
        ;;
    *)
        echo "ERROR: unknown mode '${MODE}' (expected: bf16fold, full, or all)" >&2
        exit 2
        ;;
esac

mkdir -p "${OUT_DIR}"

for pkg in "${PKGS[@]}"; do
    echo "[download] ${BASE_URL}/${pkg}"
    curl -fL --progress-bar "${BASE_URL}/${pkg}" -o "${OUT_DIR}/${pkg}"
done

echo "[verify] Fetching SHA256SUMS.txt and verifying checksums..."
(
    cd "${OUT_DIR}"
    curl -fsSL "${BASE_URL}/SHA256SUMS.txt" -o SHA256SUMS.txt
    for pkg in "${PKGS[@]}"; do
        grep "  ${pkg}\$" SHA256SUMS.txt | sha256sum -c -
        tar -xzf "${pkg}"
    done
    awk -v pat="${PREFIX_REGEX}" '$2 ~ pat { print }' SHA256SUMS.txt | sha256sum -c -
)
echo "[done] Verified DeepSeek-V4.1-Flash-1017-RE weights unpacked into ${OUT_DIR}/"
