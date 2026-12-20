#!/usr/bin/env python3
"""Verify a DeepSeek-V4.1-Flash-1017-RE adapter bundle (BF16-fold single-pass or full Pass-0-Untied v2)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main() -> None:
    p = argparse.ArgumentParser(
        description="Verify DeepSeek-V4.1-Flash-1017-RE adapter bundle structure, tensor norms, and optional vLLM loader"
    )
    p.add_argument("bundle_dir", type=Path, help="Path to extracted adapter directory")
    p.add_argument(
        "--mode",
        choices=("auto", "bf16fold", "full", "v1"),
        default="auto",
        help="Bundle layout to validate (default: auto-detect from files and loop.json)",
    )
    p.add_argument(
        "--check-vllm-loader",
        action="store_true",
        help="Also import dsv41_loop.math_ops.load_loop_bundle and validate load",
    )
    args = p.parse_args()

    d = args.bundle_dir
    loop_json = d / "loop.json"
    if not loop_json.is_file():
        print(f"ERROR: missing {loop_json}", file=sys.stderr)
        sys.exit(1)

    meta = json.loads(loop_json.read_text(encoding="utf-8"))
    assert meta.get("format") == "sushi-dsv41-loop-v1", f"Unexpected format: {meta.get('format')}"
    v2_meta = meta.get("v2") or {}
    untied_p0 = bool(meta.get("untied_p0", v2_meta.get("untied_p0", False)))

    mode = args.mode
    if mode == "auto":
        if untied_p0:
            has_full = (d / "entry.safetensors").is_file() and (d / "core" / "adapter.safetensors").is_file()
            mode = "full" if has_full else "bf16fold"
        else:
            mode = "v1"

    if mode == "bf16fold":
        required = [
            loop_json,
            d / "core_p0" / "adapter_config.json",
            d / "core_p0" / "adapter.safetensors",
            d / "coda" / "adapter_config.json",
            d / "coda" / "adapter.safetensors",
        ]
        lora_parts = ("core_p0", "coda")
        check_entry = False
    elif mode == "full":
        required = [
            loop_json,
            d / "entry.safetensors",
            d / "core_p0" / "adapter_config.json",
            d / "core_p0" / "adapter.safetensors",
            d / "core" / "adapter_config.json",
            d / "core" / "adapter.safetensors",
            d / "coda" / "adapter_config.json",
            d / "coda" / "adapter.safetensors",
        ]
        lora_parts = ("core_p0", "core", "coda")
        check_entry = True
    else:
        required = [
            loop_json,
            d / "entry.safetensors",
            d / "core" / "adapter_config.json",
            d / "core" / "adapter.safetensors",
            d / "coda" / "adapter_config.json",
            d / "coda" / "adapter.safetensors",
        ]
        lora_parts = ("core", "coda")
        check_entry = True

    missing = [str(x) for x in required if not x.is_file()]
    if missing:
        print(f"ERROR: missing required files for mode={mode}: {missing}", file=sys.stderr)
        sys.exit(1)

    print(
        f"[bundle] {d.name}: mode={mode} format={meta['format']} untied_p0={untied_p0} "
        f"core={meta.get('core')} coda={meta.get('coda')} "
        f"rank={meta.get('lora_rank')} scale={meta.get('lora_scale')} passes={meta.get('passes')}"
    )

    try:
        from safetensors.torch import load_file
    except ImportError:
        print("[warn] safetensors/torch not installed; skipping tensor norm inspection.")
    else:
        if check_entry:
            ent = load_file(str(d / "entry.safetensors"))
            for k in sorted(ent):
                t = ent[k].float()
                print(
                    f"  entry[{k}]: shape={tuple(t.shape)} "
                    f"l2={t.norm().item():.4f} max_abs={t.abs().max().item():.5f}"
                )
        for tag in lora_parts:
            cfg = json.loads((d / tag / "adapter_config.json").read_text(encoding="utf-8"))
            sd = load_file(str(d / tag / "adapter.safetensors"))
            a_norms = [v.float().norm().item() for k, v in sd.items() if k.endswith(".lora_a")]
            b_norms = [v.float().norm().item() for k, v in sd.items() if k.endswith(".lora_b")]
            print(
                f"  {tag}: layers={len(cfg.get('adapter_layers', []))} n_tensors={len(sd)} "
                f"lora_a_mean={sum(a_norms)/max(len(a_norms),1):.4f} "
                f"lora_b_mean={sum(b_norms)/max(len(b_norms),1):.4f} "
                f"lora_b_max={max(b_norms) if b_norms else 0.0:.4f}"
            )

    if args.check_vllm_loader:
        from dsv41_loop.math_ops import load_loop_bundle

        t1_only = mode == "bf16fold"
        bundle = load_loop_bundle(str(d), t1_only=t1_only)
        print(
            f"[vllm_loader] load_loop_bundle OK "
            f"(t1_only={t1_only}, untied_p0={bundle.untied_p0}, "
            f"core_p0={len(bundle.core_p0_lora)}, core={len(bundle.core_lora)}, coda={len(bundle.coda_lora)})"
        )

    print("BUNDLE VERIFICATION PASSED.")


if __name__ == "__main__":
    main()
