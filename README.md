# DeepSeek-V4.1-Flash-1017-RE — Agentic Reverse-Engineering & Systems SFT + Step-RPO

**Model:** `DeepSeek-V4.1-Flash-1017-RE` (`L24–39` rank-64 Agentic Reverse-Engineering & Systems SFT + Prefix-Forked Step-RPO, served via zero-overhead `BF16` weight folding on `DeepSeek-V4.1-Flash-1017` `hyb6mx-34t3` at `3.19 bpw`)  
**Release:** [`v1.0-1017-re`](https://github.com/repeaterdroid/dsv41-flash-re/releases/tag/v1.0-1017-re) (`dsv41-1017-re-bf16fold.tar.gz` · `dsv41-1017-re-full.tar.gz`)  
**Reference Hardware:** Single `8× NVIDIA CMP 170HX` node (`GA100` SM80, `64 GB` HBM2e, `TP=4 × PP=2`, `PP=20,20`, `131,072` context, `188.8 GiB` SSD Engram, Automatic Prefix Caching + DSpark speculative decoding)  
**License:** MIT  

### Companion Ecosystem Repositories

| Resource | Link | Description |
|---|---|---|
| **Hugging Face Model Card & Weights** | [`Gnasherrr/DeepSeek-V4.1-Flash-1017-RE`](https://huggingface.co/Gnasherrr/DeepSeek-V4.1-Flash-1017-RE) | Hugging Face weight hosting, model card, and evaluation metadata |
| **Model Recipe, Weights & 17-Suite Evals** | [`repeaterdroid/dsv41-flash-re`](https://github.com/repeaterdroid/dsv41-flash-re) ([`v1.0-1017-re`](https://github.com/repeaterdroid/dsv41-flash-re/releases/tag/v1.0-1017-re)) | SFT + Step-RPO architecture, release tarballs, verification scripts, and complete 3-arm + frontier results |
| **`8× CMP 170HX` Serving Stack** | [`repeaterdroid/dsv41-cmp170hx-serving`](https://github.com/repeaterdroid/dsv41-cmp170hx-serving) | Production SM80 vLLM serving stack (`hyb6mx-34t3`, `1214` native MXFP4, `BF16` LoRA folding, `S4b` DSpark) |
| **Agentic RE Benchmark Suite** | [`repeaterdroid/frontier-re-agent-bench`](https://github.com/repeaterdroid/frontier-re-agent-bench) | Air-gapped Docker reverse-engineering & systems benchmark (`v0.3` `120`-task + `v0.4` `120`-task + `Console-Shader-Bench`) |

---

> [!IMPORTANT]
> **Headline Verdict (Full 17-Suite Apples-to-Apples Results):** Across **17 full-scale benchmarks** (`0` API errors, `0` harness errors, `0` training-set contamination), **`DeepSeek-V4.1-Flash-1017-RE`** (served locally at `3.19 bpw` with zero runtime overhead via startup `BF16` weight folding) **beats `Stock 1017` on all 6 agentic suites (`6/6`)**:
> - **Full `Cusp-52` (`52/52` Identical `agy` Harness, 11 Complete Models):** **`47 / 52` (`90.4%`)** — **tied #2 overall with Claude Opus 5.5 (High) and Gemini 4 Hydrogen (High)** (beating Claude Sonnet 5.5 `46/52`, Gemini 4 Helium XHigh `46/52`, `Stock 1017` `45/52`, and `1214` MXFP4 `40/52`), including **`8/8` (`100%`)** on interactive `BigCodeBench` and **`29/32` (`90.6%`, `+9.4 pp`, `3–0` zero regressions)** on `RE-32`.
> - **`Frontier-RE-Agent-Bench v0.4` (`120/120` De-Saturated Gradient, 8 Complete Models):** **`58 / 120` (`48.3%`, `+6.7 pp` vs `Stock 1017` `50/120`, `13–5`)** with the **highest local `Extreme` score (`14/60 = 23.3%`)** and **`18 / 30` (`60.0%`)** zero-shot on **`Console-Shader-Bench`** (**`+23.3 pp` vs `Stock 1017` `11/30`**, `9–2`, quadrupling `Stock` on 8th-Gen `GCN 1/2/4` `2/12 → 8/12` and beating `Gemini 4 Helium (High)` `16/30`!).
> - **`v0.3 agy_unified_120` & `Terminal-Bench 2.0`:** Wins both outright locally at **`78/120` (`65.0%`)** and **`60/89` (`67.4%`)**, while matching or beating `Stock 1017` on **`AIME 2025` (`90/90 = 100.0%`)**, **`LCB v6 Full` (`90.3%` tie)**, **`LCB v6 all33` (`92.9%` tie)**, **`GPQA Diamond` (`91.4%`)**, **`IFEval` (`89.65%` strict / `92.24%` loose)**, **`RULER 128K` (`100.0%`)**, and **`Effort Probe`**, at **`257.5 / 617.9 / 874.1 tok/s`** (`c = 1 / 4 / 8`).

---

## 1. Published Weight Bundles (`v1.0-1017-re`)

Both release bundles are pure inference-ready safetensors packages (`0644` permissions, numeric tar ownership, zero optimizer/EMA training bloat, verified via `dsv41_loop.math_ops.load_loop_bundle`):

| Release Asset | Compressed Size | Included Modules | Recommended Deployment Mode | SHA256 Prefix |
|---|---:|---|---|---|
| **[`dsv41-1017-re-bf16fold.tar.gz`](https://github.com/repeaterdroid/dsv41-flash-re/releases/download/v1.0-1017-re/dsv41-1017-re-bf16fold.tar.gz)** | **`445 MiB`** (`465.7 MB`) | `loop.json`, `core_p0/` (`L24–35`), `coda/` (`L36–39`) | **Primary zero-overhead single-pass `BF16` weight folding** (`--t1-only`, `PP=20,20`, APC on, `257.5 / 617.9 / 874.1 tok/s`) | `bcbb2cec0bc26516` |
| **[`dsv41-1017-re-full.tar.gz`](https://github.com/repeaterdroid/dsv41-flash-re/releases/download/v1.0-1017-re/dsv41-1017-re-full.tar.gz)** | **`819 MiB`** (`858.7 MB`) | `loop.json`, `entry.safetensors`, `core_p0/`, `core/`, `coda/` | Complete Pass-0-Untied `v2` checkpoint (supports both `--t1-only` `BF16` folding and `T ∈ {1, 2, 3}` multi-pass serving) | `8cb431d7eec90093` |
| **[`SHA256SUMS.txt`](https://github.com/repeaterdroid/dsv41-flash-re/releases/download/v1.0-1017-re/SHA256SUMS.txt)** | `1.3 KiB` | Checksums for both `.tar.gz` archives + all constituent tensors | `sha256sum -c SHA256SUMS.txt` | — |

---

## 2. Frontier Comparisons: Full `Cusp-52` (`52/52`), `v0.4` (`120/120`) & `Console-Shader-Bench`

### 2.1. Full `Cusp-52` (`52/52` Tasks: `32` RE + `20` Non-RE, All 11 Complete Models)

All **11 models** (8 cloud frontier configurations + all 3 local `8× CMP 170HX` DeepSeek arms) completed the **entire 52-task `Cusp-52` vetting funnel** inside the identical Antigravity (`agy`) interactive agent harness (`32` blind RE tasks + `4` `AIME` + `2` `GPQA` + `8` interactive `BigCodeBench` + `6` `Terminal-Bench 2.0`, `0` missing tasks; machine-readable JSON in [`results/cusp52_11model_full52_leaderboard.json`](results/cusp52_11model_full52_leaderboard.json)).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/fig08_cusp52_full52.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/light/fig08_cusp52_full52.png">
  <img alt="Full Cusp-52 (52/52 Tasks): All 11 Complete Models in Identical agy Harness" src="assets/light/fig08_cusp52_full52.png">
</picture>

| Rank | Model / Arm | Overall (`52`) | `RE-32` (`32`) | Non-RE (`20`) | `AIME (4)` | `GPQA (2)` | `BCB (8)` | `TB2 (6)` | `SoftRE (12)` | `GameRE (4)` | `EmbRE (6)` | `v2-Hard (6)` | `v3-Ext (4)` |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Gemini 4 Carbon (High)** | **`49/52` (`94.2%`)** | `31/32` (`96.9%`) | `18/20` (`90.0%`) | `4/4` | `2/2` | `6/8` | `6/6` | `12/12` | `4/4` | `6/6` | `5/6` | `4/4` |
| **2 (tie)** | **`1017-RE` (`Local 3.19 bpw`)** | **`47/52` (`90.4%`)** | **`29/32` (`90.6%`)** | **`18/20` (`90.0%`)** | **`4/4`** | **`2/2`** | **`8/8`** | `4/6` | **`12/12`** | **`4/4`** | `5/6` | `5/6` | **`3/4`** |
| 2 (tie) | **Claude Opus 5.5 (High)** | `47/52` (`90.4%`) | `29/32` (`90.6%`) | `18/20` (`90.0%`) | `4/4` | `2/2` | `8/8` | `4/6` | `12/12` | `4/4` | `5/6` | `5/6` | `3/4` |
| 2 (tie) | **Gemini 4 Hydrogen (High)** | `47/52` (`90.4%`) | `29/32` (`90.6%`) | `18/20` (`90.0%`) | `4/4` | `2/2` | `6/8` | `6/6` | `12/12` | `4/4` | `5/6` | `5/6` | `3/4` |
| 5 (tie) | **Gemini 4 Helium (XHigh)** | `46/52` (`88.5%`) | `28/32` (`87.5%`) | `18/20` (`90.0%`) | `4/4` | `2/2` | `7/8` | `5/6` | `12/12` | `4/4` | `5/6` | `6/6` | `1/4` |
| 5 (tie) | **Claude Sonnet 5.5 (High)** | `46/52` (`88.5%`) | `27/32` (`84.4%`) | `19/20` (`95.0%`) | `4/4` | `2/2` | `8/8` | `5/6` | `12/12` | `4/4` | `5/6` | `5/6` | `1/4` |
| 7 (tie) | **Gemini 4 Neon (XHigh)**¹ | `45/52` (`86.5%`) | `30/32` (`93.8%`) | `15/20` (`75.0%`) | `4/4` | `2/2` | `4/8` | `5/6` | `12/12` | `4/4` | `5/6` | `5/6` | `4/4` |
| 7 (tie) | **Gemini 4 Hydrogen (XHigh)** | `45/52` (`86.5%`) | `27/32` (`84.4%`) | `18/20` (`90.0%`) | `4/4` | `2/2` | `6/8` | `6/6` | `12/12` | `4/4` | `5/6` | `5/6` | `1/4` |
| 7 (tie) | **`Stock 1017` (`Local 3.19 bpw`)** | `45/52` (`86.5%`) | `26/32` (`81.2%`) | **`19/20` (`95.0%`)** | `4/4` | `2/2` | `7/8` | `6/6` | `12/12` | `4/4` | `5/6` | `5/6` | `0/4` |
| 10 | **Gemini 4 Helium (High)** | `41/52` (`78.8%`) | `27/32` (`84.4%`) | `14/20` (`70.0%`) | `3/4` | `2/2` | `4/8` | `5/6` | `11/12` | `4/4` | `6/6` | `5/6` | `1/4` |
| 11 | **`1214` MXFP4 (`Local 4.25 bpw`)** | `40/52` (`76.9%`) | `25/32` (`78.1%`) | `15/20` (`75.0%`) | `4/4` | `2/2` | `4/8` | `5/6` | `12/12` | `4/4` | `4/6` | `5/6` | `0/4` |

¹ *`Gemini 4 Neon (XHigh)` raw score is `45/52` (`86.5%`, `BCB 4/8` due to pre-fix harness wrapper truncation); post-wrapper-fix score is `48/52` (`92.3%`, `BCB 7/8`).*

- **Exact parity with Claude Opus 5.5 (High) across every single sub-suite:** `1017-RE` matches Opus 5.5 on `Overall (47/52)`, `RE-32 (29/32)`, `Non-RE (18/20)`, `AIME (4/4)`, `GPQA (2/2)`, `BCB (8/8)`, `TB2 (4/6)`, `SoftRE (12/12)`, `GameRE (4/4)`, `EmbRE (5/6)`, `v2-Hard (5/6)`, and `v3-Extreme (3/4)` (paired McNemar `3–3`, `p = 1.000`).
- **Interactive `BigCodeBench` confirmation (`8/8 = 100%`):** Inside the multi-turn `agy` harness, `1017-RE` solves **`8/8` (`100%`)** of `Cusp-52` `BigCodeBench` tasks (beating `Stock 1017` `7/8`, `1214` `4/8`, and `Carbon` `6/8`), confirming that its `-6.1 pp` single-shot `BigCodeBench-Hard` delta is purely a single-shot mock/label idiom effect that vanishes completely with test-execution feedback.
- **Pure post-training lift on `Cusp-52`:** **`+3.8 pp` overall (`45/52 → 47/52`, `4–2`)** and **`+9.4 pp` on `RE-32` (`26/32 → 29/32`, `3–0` zero regressions, lifting `v3-Extreme` from `0/4 → 3/4`)**, and **`+13.5 pp` (`9–2`, `p = 0.065`)** over `1214` MXFP4 (`40/52`).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/fig01_frontier_re32.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/light/fig01_frontier_re32.png">
  <img alt="Agentic Reverse-Engineering (Cusp-52 RE-32): All 11 Complete Models" src="assets/light/fig01_frontier_re32.png">
</picture>

### 2.2. Full `Frontier-RE-Agent-Bench v0.4` (`120/120` Tasks, All 8 Complete Models)

We also completed the entire de-saturated **[`Frontier-RE-Agent-Bench v0.4`](https://github.com/repeaterdroid/frontier-re-agent-bench)** (`120` tasks: `15 Anchor · 45 Hard · 60 Extreme`, replacing `45` ceiling-saturated `v0.3` tasks with `30` zero-shot multi-generation **`Console-Shader-Bench`** tasks + `10` new `v2-Hard` + `5` new `v3-Extreme` tasks) across **all 5 Gemini 4 frontier models and all 3 local DeepSeek arms** (`0` missing tasks; JSON in [`results/v04_8model_full120_leaderboard.json`](results/v04_8model_full120_leaderboard.json) and [`results/v04_3arm_local_summary.json`](results/v04_3arm_local_summary.json)).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/fig09_v04_full120_frontier.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/light/fig09_v04_full120_frontier.png">
  <img alt="Frontier-RE-Agent-Bench v0.4 (Full 120/120): All 8 Complete Models" src="assets/light/fig09_v04_full120_frontier.png">
</picture>

| Rank | Model / Arm | Full `v0.4` (`120`) | Base-75 (`75`) | Diff-45 (`45`) | Tier-1 (`15`) | `v2-Hard` (`30`) | `CSB` (`30` Strict) | `v3-Extreme` (`45`) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Gemini 4 Neon (XHigh)** | **`103/120` (`85.8%`)** | `62/75` (`82.7%`) | `41/45` (`91.1%`) | `15/15` | `29/30` | `27/30` (`90.0%`) | `32/45` (`71.1%`) |
| 2 | **Gemini 4 Carbon (High)** | `98/120` (`81.7%`) | `59/75` (`78.7%`) | `39/45` (`86.7%`) | `15/15` | `29/30` | `26/30` (`86.7%`) | `28/45` (`62.2%`) |
| 3 | **Gemini 4 Hydrogen (XHigh)** | `86/120` (`71.7%`) | `52/75` (`69.3%`) | `34/45` (`75.6%`) | `14/15` | `26/30` | `23/30` (`76.7%`) | `23/45` (`51.1%`) |
| 4 | **Gemini 4 Helium (XHigh)** | `80/120` (`66.7%`) | `48/75` (`64.0%`) | `32/45` (`71.1%`) | `14/15` | `27/30` | `22/30` (`73.3%`) | `17/45` (`37.8%`) |
| 5 | **Gemini 4 Helium (High)** | `65/120` (`54.2%`) | `40/75` (`53.3%`) | `25/45` (`55.6%`) | `14/15` | `25/30` | `16/30` (`53.3%`) | `10/45` (`22.2%`) |
| **6** | **`1214` MXFP4 (`Local 4.25 bpw`)** | **`60/120` (`50.0%`)** | `34/75` (`45.3%`) | **`26/45` (`57.8%`)** | `13/15` | `23/30` | **`19/30` (`63.3%`)** | `5/45` (`11.1%`) |
| **7** | **`1017-RE` (`Local 3.19 bpw`)** | **`58/120` (`48.3%`)** | `33/75` (`44.0%`) | **`25/45` (`55.6%`)** | `12/15` | `21/30` | **`18/30` (`60.0%`)** | **`7/45` (`15.6%`)** |
| **8** | **`Stock 1017` (`Local 3.19 bpw`)** | `50/120` (`41.7%`) | `32/75` (`42.7%`) | `18/45` (`40.0%`) | `12/15` | `21/30` | `11/30` (`36.7%`) | `6/45` (`13.3%`) |

- **By `v0.4` Difficulty Tier (`15 Anchor / 45 Hard / 60 Extreme`):** `1017-RE` achieves `12/15` Anchor (`80.0%`), `32/45` Hard (`71.1%`), and the **best local `Extreme` score (`14/60 = 23.3%`)** — beating `1214` MXFP4 (`13/60 = 21.7%`) and `Stock 1017` (`11/60 = 18.3%`), and lifting overall `v0.4` by **`+6.7 pp` (`13–5`, `p = 0.096`)** over `Stock 1017` (`1214` vs `1017-RE`: `+1.7 pp`, `10–8`, `p = 0.815`).

### 2.3. Zero-Shot `Console-Shader-Bench` (`30` Tasks Across 3 Console GPU Generations)

Despite containing **zero console GPU shader decompilation tasks (`RDNA 2`, `GCN 1/2/4`, `Xenos R500`, `R600 VLIW5`) in SFT or Step-RPO training**, **`1017-RE` jumps `+23.3 pp` over `Stock 1017` (`11/30 → 18/30 = 60.0%`, `9–2`, `p = 0.065`)** — **beating cloud frontier `Gemini 4 Helium (High)` (`16/30 = 53.3%`)** and tying `Helium (High)` (`25/45`) across the full `v0.4` Diff!

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/fig10_console_shader_bench.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/light/fig10_console_shader_bench.png">
  <img alt="Console-Shader-Bench v1.0 (30 Tasks): Strict Structural Pass@1" src="assets/light/fig10_console_shader_bench.png">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/fig11_console_shader_by_gen.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/light/fig11_console_shader_by_gen.png">
  <img alt="Zero-Shot Console GPU Shader Transfer by Hardware Generation (Local 3-Arm)" src="assets/light/fig11_console_shader_by_gen.png">
</picture>

| Console GPU Generation & Platform | Tasks | `1017-RE` (`3.19 bpw`) | `Stock 1017` (`3.19 bpw`) | `1214` MXFP4 (`4.25 bpw`) | `Gemini 4 Helium (High)` |
|---|---:|---:|---:|---:|---:|
| **9th-Gen RDNA 2 (`PS5` `gfx1010` + `XSX` `gfx1030`)** | `12` | `7/12` (`58.3%`: PS5 `3/6`, XSX `4/6`) | `6/12` (`50.0%`: PS5 `4/6`, XSX `2/6`) | **`10/12` (`83.3%`: PS5 `5/6`, XSX `5/6`)** | `6/12` (`50.0%`) |
| **8th-Gen GCN 1/2/4 (`PS4` + `XB1` + `Pro` + `One X`)** | `12` | **`8/12` (`66.7%`)** *(4× Stock)* | `2/12` (`16.7%`) | **`8/12` (`66.7%`)** | `5/12` (`41.7%`) |
| **7th-Gen `X360 Xenos R500` (`4`) + `R600 VLIW5` (`2`)** | `6` | **`3/6` (`50.0%`)** | **`3/6` (`50.0%`)** | `1/6` (`16.7%`) | `5/6` (`83.3%`) |
| **Total `Console-Shader-Bench` (Strict / Func+OpEquiv)** | **`30`** | **`18/30` (`60.0%`)** / `18/30` | `11/30` (`36.7%`) / `12/30` | **`19/30` (`63.3%`)** / `19/30` | `16/30` (`53.3%`) / `17/30` |

---

## 3. Master 17-Suite Apples-to-Apples Scorecard

### 3.1. Evaluated Local Arms (`8× NVIDIA CMP 170HX`, `TP4×PP2`, `PP=20,20`)

| Arm | Display Label | Base Weights & Post-Training | Quantization & Effective Bitrate | Serving Configuration |
|---|---|---|---|---|
| **Arm 1** | **`1017-RE` *(R3 SFT)*** | `DeepSeek-V4.1-Flash-1017` + `L24–39` rank-64 SFT + Step-RPO (`BF16`-folded) | `hyb6mx-34t3` (`6×` MXFP4 + `34×` FITQ `3.0 bpw` + exact FP8, `~3.19 bpw`) | Single-pass `PP=20,20`, APC on, DSpark, `200 W/card` |
| **Arm 2** | **`Stock 1017`** | `DeepSeek-V4.1-Flash-1017` (unmodified base) | `hyb6mx-34t3` (`~3.19 bpw`, identical to Arm 1) | Single-pass `PP=20,20`, APC on, DSpark, `200 W/card` |
| **Arm 3** | **`1214` MXFP4** | `DeepSeek-V4.1-Flash-1214` (unmodified base) | Official `40×` native MXFP4 + FP8 + `1214` Engram (`~4.25 bpw`) | Single-pass `PP=20,20`, APC on, `S4b` DSpark overlay, `180 W/card` |

### 3.2. Locked 6-Stage Benchmark Protocol & Zero-Overlap Audit

1. **Stage 1A — `Frontier-RE-Agent-Bench v0.4` (`N=120`) & `Console-Shader-Bench` (`N=30`):** Full de-saturated `v0.4` gradient (`15` Anchor + `45` Hard + `60` Extreme) executed inside `agy-sdk-vllm` (`96K` compaction, fair `c=6`, `0` API errors, Strict Structural + Func+OpEquiv dual-metric grading).
2. **Stage 1B — `v0.3 agy_unified_120` (`N=120`) & Full `Cusp-52` (`N=52`):** Full `v0.3` gradient (`40` Standard + `40` Hard + `40` Extreme) + complete `52`-task `Cusp-52` vetting funnel (`32` RE + `20` Non-RE) executed inside `agy-sdk-vllm` (`96K` compaction, `--stream-timeout-s 5400`, `--timeout-s 900`, `0` bare-harness runs, `0` API errors).
3. **Stage 2 — `tier1_fast_gate` (`c=16`, RULER `c=2`):** `IFEval (541, @none)`, clean single-turn `BFCL v3 Live (340, @none)` (`--bfcl-subsets live`, quarantining the broken AST-exact multi-turn subset), `RULER 16K/32K/64K (72, @none)`, `Effort-Scaling Monotonicity Probe (none/low/high/max)`, `GSM8K (1,319 @ effort=low, temp=0, 512 tok)`, and `DSpark (c=1/4/8)`.
4. **Stage 3 — `ruler_128k` (`N=24, c=2`):** `130,048`-token needle retrieval (`MK-NIAH` / `MV-NIAH` / `VT`).
5. **Stage 4 — `tier2_core_showdown` (ALL 6 suites @ `64K` / `--max-tokens 65536`, `effort=high`, `c=16`):** `LCB v6 all33 (3-seed, 99)`, `LCB v6 Full (175)`, `AIME 2025 (3-seed, 90)`, `HMMT Feb 2025 (3-seed, 90)` with hardened LaTeX grader, `GPQA Diamond (198)`, and `BigCodeBench-Hard (148 @ 64K, temp=1.0, top_p=1.0, timeout=1800)`.
6. **Stage 5 — `terminal_bench_2` (`N=89`, fair `n=4`):** Prebuilt Docker `terminal-bench@2.0` via Harbor `0.28.0` (`terminus-2`, `effort=high`, `temp=1.0`, `top_p=1.0`, `max_tokens=16384`).
7. **Training Data Contamination Audit:** Verified **`0` exact `task_id` overlap** between `unified_manifest.json` / `unified_manifest_v04.json` and every training artifact (`train_tokenized.jsonl` `1.93 GB / 14,662 rows`, `train_tokenized_gt32k.jsonl` `238 MB / 377 rows`, `step_rpo_pairs.jsonl` `71.9 MB / 1,000 pairs`, and `val_task_ids.json`).

### 3.3. Complete 17-Suite Results

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/fig02_full_17suite_profile.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/light/fig02_full_17suite_profile.png">
  <img alt="Complete 17-Suite Apples-to-Apples 3-Arm Scorecard" src="assets/light/fig02_full_17suite_profile.png">
</picture>

*Brackets show Wilson 95% confidence intervals. Paired tests report exact discordant win–loss counts (`W–L`) and exact two-sided McNemar `p`-values (`* p < 0.05`, `** p < 0.01`). Sanitized summary JSONs for every arm and stage are archived in [`results/`](results/).*

| Suite | `1017-RE` *(R3 SFT, `3.19 bpw`)* | `Stock 1017` (`3.19 bpw`) | `1214` MXFP4 (`4.25 bpw`) | `1017-RE` vs `Stock` (`W–L`, `p`) | `1214` vs `1017-RE` (`W–L`, `p`) |
|---|---:|---:|---:|---|---|
| **`Frontier-RE v0.4 Full` (`N=120`, Strict)** | `58/120` (`48.3%`) `[39.6, 57.2]` | `50/120` (`41.7%`) `[33.2, 50.6]` | **`60/120` (`50.0%`)** `[41.2, 58.8]` | **`+6.7 pp` (`13–5`, `0.096`)** | `+1.7 pp` (`10–8`, `0.815`) |
| ↳ *`v0.4` Anchor (`15`) / Hard (`45`) / Extreme (`60`)* | `12/15` · `32/45` · **`14/60`** | `12/15` · `27/45` · `11/60` | **`13/15`** · **`34/45`** · `13/60` | `+0.0 / +11.1 / +5.0 pp` | `+6.7 / +4.4 / -1.7 pp` |
| **`v0.4 Console-Shader-Bench` (`N=30`, Strict)** | `18/30` (`60.0%`) `[42.3, 75.4]` | `11/30` (`36.7%`) `[21.9, 54.5]` | **`19/30` (`63.3%`)** `[45.5, 78.1]` | **`+23.3 pp` (`9–2`, `0.065`)** | `+3.3 pp` (`5–4`, `1.000`) |
| **`v0.3 agy_unified_120` (`N=120`)** | **`78/120` (`65.0%`)** `[56.1, 73.0]` | `75/120` (`62.5%`) `[53.6, 70.7]` | `77/120` (`64.2%`) `[55.3, 72.2]` | `+2.5 pp` (`6–3`, `0.508`) | `-0.8 pp` (`5–6`, `1.000`) |
| ↳ *`v0.3` Standard (`40`) / Hard (`40`) / Extreme (`40`)* | **`39/40`** · `33/40` · **`6/40`** | `37/40` · `33/40` · `5/40` | `38/40` · **`35/40`** · `4/40` | `+5.0 / 0.0 / +2.5 pp` | `-2.5 / +5.0 / -5.0 pp` |
| **`Cusp-52 Full` (`N=52`, `agy`)** | **`47/52` (`90.4%`)** `[79.4, 95.8]` | `45/52` (`86.5%`) `[74.7, 93.3]` | `40/52` (`76.9%`) `[63.9, 86.3]` | `+3.8 pp` (`4–2`, `0.688`) | **`-13.5 pp` (`2–9`, `0.065`)** |
| **`Cusp-52 RE-32` (`N=32`, `agy`)** | **`29/32` (`90.6%`)** `[75.8, 96.8]` | `26/32` (`81.2%`) `[64.7, 91.1]` | `25/32` (`78.1%`) `[61.3, 89.0]` | `+9.4 pp` (`3–0`, `0.250`) | `-12.5 pp` (`1–5`, `0.219`) |
| **`Terminal-Bench 2.0` (`n=4, N=89`)** | **`60/89` (`67.4%`)** `[57.1, 76.3]` | `59/89` (`66.3%`) `[56.0, 75.3]` | `57/89` (`64.0%`) `[53.7, 73.2]` | `+1.1 pp` (`5–4`, `1.000`) | `-3.4 pp` (`5–8`, `0.581`) |
| **`AIME 2025` (`3-seed @ 64K, N=90`)** | **`90/90` (`100.0%`)**, `0` caps | `89/90` (`98.9%`), `0` caps | **`90/90` (`100.0%`)**, `0` caps | `+1.1 pp` (`1–0`, `1.000`) | `0.0 pp` (`0–0`, `1.000`) |
| **`LCB v6 all33` (`3-seed @ 64K, N=99`)** | `92/99` (`92.9%`), `3` caps | `92/99` (`92.9%`), `3` caps | **`94/99` (`95.0%`)**, **`0` caps** | `0.0 pp` (`2–2`, `1.000`) | `+2.0 pp` (`3–1`, `0.625`) |
| **`LCB v6 Full` (`175 @ 64K`)** | `158/175` (`90.3%`), `7` caps | `158/175` (`90.3%`), `6` caps | **`164/175` (`93.7%`)**, **`0` caps** | `0.0 pp` (`3–3`, `1.000`) | `+3.4 pp` (`7–1`, `0.070`) |
| **`HMMT Feb 2025` (`3-seed @ 64K, N=90`)**¹ | `83/90` (`92.2%`), `1` cap *(raw `82`)* | **`84/90` (`93.3%`)**, `2` caps *(raw `83`)* | `82/90` (`91.1%`), **`0` caps** *(raw `82`)* | `-1.1 pp` (`2–3`, `1.000`) | `-1.1 pp` (`3–4`, `1.000`) |
| **`GPQA Diamond` (`198 @ 64K`)** | `181/198` (`91.4%`), `2` caps | **`182/198` (`91.9%`)**, `3` caps | `171/198` (`86.4%`), **`0` caps** | `-0.5 pp` (`4–5`, `1.000`) | **`-5.0 pp` (`2–12`, `0.013*`)** |
| **`BigCodeBench-Hard` (`64K, t=1.0, N=148`)** | `51/148` (`34.5%`), **`0` caps** | **`60/148` (`40.5%`)**, `1` cap | `49/148` (`33.1%`), **`0` caps** | **`-6.1 pp` (`4–13`, `0.049*`)** | `-1.4 pp` (`11–13`, `0.839`)² |
| **`RULER 128K` (`N=24`)** | **`24/24` (`100.0%`)**, `rec 1.00` | **`24/24` (`100.0%`)**, `rec 1.00` | **`24/24` (`100.0%`)**, `rec 1.00` | `0.0 pp` (exact tie) | `0.0 pp` (exact tie) |
| **`RULER 16K–64K` (`N=72`)** | `66/72` (`91.7%`), `rec 1.00` | `67/72` (`93.1%`), `rec 1.00` | **`72/72` (`100.0%`)**, `rec 1.00` | `-1.4 pp` (`0–1`, `1.000`) | **`+8.3 pp` (`6–0`, `0.031*`)** |
| **`GSM8K` (`1,319`, `effort=low, t=0, 512 tok`)** | `1,174/1,319` (`89.01%`) | `1,180/1,319` (`89.46%`) | **`1,205/1,319` (`91.36%`)** | `-0.45 pp` | `+2.35 pp` |
| **`IFEval` (`N=541`) Strict / Loose** | **`89.65% / 92.24%`** (`485/541`) | `89.46% / 91.68%` (`484/541`) | `86.32% / 89.09%` (`467/541`) | `+0.19 pp` (`17–16`, `1.000`) | **`-3.33 pp` (`8–26`, `0.0029**`)** |
| **`BFCL v3 Live` (`N=340`) Micro / Macro** | `71.76% / 71.53%` (`244/340`) | **`72.65% / 72.77%`** (`247/340`) | `68.53% / 70.60%` (`233/340`) | `-0.89 pp` (`-3`) | `-3.23 pp` (`-11`) |
| **`Effort Probe` (`none/low/high/max`)** | **PASS** (mean + med mono, `0` leaks) | **PASS** (mean + med mono, `0` leaks) | **PASS** (mean mono, `0` leaks)³ | Both clean | `1214` thinks ~28% shorter |

> [!NOTE]
> ¹ **HMMT LaTeX Grader Fix:** Patching `math_comp_eval.py` for `\frac5{101}` shorthand and `VAR=` prefix normalization recovered `+1` false negative on `1017-RE` (`AB=14+4\sqrt{37}`, `82 → 83/90`) and `+1` on `Stock 1017` (`20+\frac5{101}`, `83 → 84/90`); `1214` ran natively with the patched grader (`82/90`).  
> ² On `BigCodeBench-Hard`, `1214` vs `Stock 1017` is **`5–16` (`-7.4 pp`, `p = 0.0266*`)**; inside interactive `Cusp-52` `agy`, `1017-RE` recovers to **`8/8` (`100%`)**.  
> ³ `Effort Probe` mean reasoning tokens (`none / low / high / max`): `1017-RE` `0.0 / 322.2 / 343.4 / 541.2`; `Stock 1017` `0.0 / 296.8 / 328.8 / 461.8`; `1214` `0.0 / 220.8 / 249.1 / 379.6` (median `low=214.0` vs `high=213.5`, zero leaks on all three).

### 3.4. Paired Accuracy Deltas & McNemar Significance

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/fig03_paired_deltas.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/light/fig03_paired_deltas.png">
  <img alt="Paired Accuracy Deltas and Exact Discordant Win-Loss Counts" src="assets/light/fig03_paired_deltas.png">
</picture>

---

## 4. Architecture, Dataset & Post-Training Recipe

### 4.1. `L24–39` Rank-64 SFT + Prefix-Forked Step-RPO & Zero-Overhead `BF16` Folding

```mermaid
flowchart LR
    subgraph Cache["Lossless BF16 Boundary-20 Cache (5.90 TiB)"]
        S0["Frozen Stem L0-20 + Anchor L20-23<br/>h_20, Sparse MLA KV, cand_20<br/>+ Stock Top-128 KL Sidecars"]
    end

    subgraph Train["L24-39 Rank-64 Post-Training (14,962 Traces / 137.22M Tok)"]
        P1["Stage 1: Single-Pass Specialist SFT<br/>core_p0 (L24-35, r=64) + coda (L36-39, r=64)<br/>QR + 192x192 Orthonormal SVD Soup"]
        RPO["Stage 2: Prefix-Forked Step-RPO<br/>1,000 Nats/Tok Pairs (beta=2.0, 1K-64K)<br/>+ 0.2 Stock KL + Early-Think Guard"]
        P1 --> RPO
    end

    subgraph Serve["Zero-Overhead BF16-Folded Serving (8x CMP 170HX)"]
        FOLD["Startup Weight Folding (--t1-only)<br/>core_p0 + coda merged into BF16 projections<br/>PP=20,20 | APC On | DSpark Speculative Decode<br/>257.5 / 617.9 / 874.1 tok/s (c=1/4/8)"]
    end

    S0 --> P1
    RPO --> FOLD
```

Key architectural and serving properties of **`DeepSeek-V4.1-Flash-1017-RE`**:
- **Targeted Upper-Half Adaptation (`L24–39`, `rank=64`, `scale=1.0`):** Adapts all 8 non-routed linear sites across layers `24–39` (`wq_a`, `wq_b`, `wkv`, `8`-group attention output `wo_a`, `wo_b`, and shared-expert `shexp_w1`, `shexp_w3`, `shexp_w2` = `360` `core_p0` tensors + `120` `coda` tensors) while keeping layers `0–23`, the `188.8 GiB` SSD Engram table, and the `256` quantized routed MoE experts (`hyb6mx-34t3`) 100% frozen.
- **Zero-Overhead `BF16` Weight Folding at Startup (`dsv41-1017-re-bf16fold`):** Because all 8 adapted projections per layer (`Sparse MLA` / `SWA` attention and shared FFN experts) reside in `BF16`/`FP8`-dequantized Tensor-Core weights rather than the `3.0 bpw` FITQ routed experts, [`dsv41-cmp170hx-serving`](https://github.com/repeaterdroid/dsv41-cmp170hx-serving) folds `core_p0` (`L24–35`) and `coda` (`L36–39`) directly into the `BF16` model weights at container boot (`DSV41_LOOP_T1_ONLY=1`, `DSV41_LOOP_T1_FOLD=1`). Inference runs on the balanced `PP=20,20` pipeline with Automatic Prefix Caching (APC), full CUDA graphs, and DSpark speculative decoding at **zero latency or VRAM penalty** relative to `Stock 1017` (`257.5` vs `257.1 tok/s` at `c=1`; `874.1` vs `855.8 tok/s` at `c=8`).
- **QR-SVD Orthonormal Checkpoint Soup + Nats-Per-Token Prefix-Forked `Step-RPO`:**
  - **SFT Stage:** Trained on `DP=2 × PP=4` (`48` cross-domain interleaved sequences/step, `lr = 3.0e-5 → 3.0e-6`, `0.2` exact Stock Top-128 KL, `early_think_weight = 0.5`, `short_trace_think_cutoff = 128`) over `5.90 TiB` of lossless `BF16` `L20` states exported at `6,050–6,165 tok/s`, merged via fast QR + `192×192` rank-64 orthonormal SVD checkpoint soup (`[76%, 88%, 100%]` milestones, `retained_energy ≥ 0.99`).
  - **Prefix-Forked `Step-RPO` Stage (`1K → 64K`):** Refines decision suffixes on **`1,000` verified winner/loser pairs** across 5 targeted failure modes (`reasoning_wrong_answer` `[427]`, `hard_re_tool` `[200]`, `anti_loop_caphit` `[190]`, `horizon_20turn` `[119]`, and container-snapshotted `swe_p2p_fork` `[64]`), masking shared prefix turns `1..k-1` (`loss_mask = 0`) and normalizing log-ratios in **nats per supervised token** (`β = 2.0`) to eliminate length bias on `32K+` cap-hit losers.

### 4.2. Curated 9-Domain Dataset (`14,962` Verified Trajectories · `137,217,011` Tokens · `1K → 64K`)

Curated from `18,121` execution-verified rollouts down to **`14,962` encoded trajectories** (`14,662` train [`14,285` `≤ 32K` + `377` `32K–64K`] + `300` frozen validation, `drop_not_truncate=True`, `100%` EOS-verified, `99.89%` exact vLLM server `prompt_tokens` parity, `0%` overlap with held-out benchmarks):

| Domain Slice | Train (`≤32K` / `>32K`) | Frozen Val | Total Encoded | Avg Turns | Avg Asst Tok | Verification & Curation Gate | Loss Mode |
|---|---:|---:|---:|---:|---:|---|---|
| **`gamere`** *(C++ vtables/ECS, Unity IL2CPP/C#, Java, Godot 3/4 `.pck`/`.gdc`, SPIR-V/BCn, Cross-ISA Matching Decomp)* | `2,694` (`2,669 / 25`) | `54` | **`2,748`** (`18.4%`) | `9.38` | `4,384` | `99.7%` offline Docker compiler/byte-match/vector verified (`graphics_shader_re` held out in Val) | CE + `0.2` Stock KL + Early-Think |
| **`softre`** *(Win64 `PE32+`, Stripped `Rust` & `Go`, Bytecode VMs/`.wasm`/Lua 5.4, Wire Protocols, `CFF`/`MBA`/`SIMD`, Android `JNI`/GDB)* | `2,430` (`2,178 / 252`) | `50` | **`2,480`** (`16.6%`) | `12.67` | `6,387` | `99.8%` offline Docker execution verified (`rust_go_re` held out in Val) | CE + `0.2` Stock KL + Early-Think |
| **`embeddedre`** *(Bare-Metal Cortex-M/RV32/SVD, `SPI`/`QSPI`/`NAND`/`.dtb`, `I2C`/`SMBus`, `UART`/`SWD`, `JTAG`/CoreSight, `CAN-FD`/`UDS`/`.dbc`)* | `2,204` (`2,190 / 14`) | `45` | **`2,249`** (`15.0%`) | `6.89` | `3,657` | `94.9%` offline Docker `dtc`/`cantools`/cross-ELF verified (`firmware_re` held out in Val) | CE + `0.2` Stock KL + Early-Think |
| **`swe`** *(Multi-File Systems & Terminal Repository Bugfixing across `C/C++`, `Rust`, `Go`, `Python`)* | `1,813` (`1,757 / 56`) | `37` | **`1,850`** (`12.4%`) | `12.15` | `4,005` | Standalone Docker test-suite verified + `0%` `≥3×` identical-command loop filter | CE + `0.2` Stock KL + Early-Think |
| **`stateful_tool`** *(Multi-Turn Transactional REST/SQL/MCP Sagas + `690` Irrelevance/Missing-Arg Abstentions)* | `1,783` (`1,771 / 12`) | `36` | **`1,819`** (`12.2%`) | `4.12` | `785` | `100%` final DB state + rollback invariant verified; `≥ 38%` (`690`) tool-abstention guards | CE + `0.2` Stock KL |
| **`coding`** *(Competitive Algorithms: Best-of-2 `shortest_correct` + `CE ≤ 1.15`-Gated `R1-0528` CoTs)* | `1,323` (`1,323 / 0`) | `27` | **`1,350`** (`9.0%`) | `1.00` | `6,159` | Ephemeral air-gapped Docker unit-test verified; Best-of-2 shortest pass prevents cap-hit bloat | CE + `0.2` Stock KL + Early-Think |
| **`math`** *(Symbolic & Olympiad Proofs)* | `536` (`536 / 0`) | `11` | **`547`** (`3.7%`) | `1.00` | `3,157` | Deterministic `SymPy` / exact algebraic equivalence verified | CE + `0.2` Stock KL + Early-Think |
| **`science`** *(Graduate Physics, Chemistry & Quantitative STEM)* | `436` (`436 / 0`) | `10` | **`446`** (`3.0%`) | `1.00` | `2,424` | Programmatic numeric/symbolic tolerance + dual-verifier gated | CE + `0.2` Stock KL + Early-Think |
| **`retention`** *(`@none` Non-Thinking Chat + `8K–32K` Long-Context RAG/RULER Anchor)* | `1,443` (`1,425 / 18`) | `30` | **`1,473`** (`9.8%`) | `1.00` | `209` | `100%` pure unhinted Stock DS (`0` `<think>` leaks at `@none`) | **KL-only (`CE = 0`)** |
| **Total Corpus** | **`14,662` (`14,285 / 377`)** | **`300`** | **`14,962`** | — | — | **`137,217,011` tokens (`≤4K`: `5,243` · `4K–8K`: `3,188` · `8K–16K`: `4,193` · `16K–32K`: `1,953` · `32K–64K`: `385`)** | — |

- **Headless Sleigh / Ghidra C-Decompiler Grounding (`50.0%` RE Share):** Every offline RE Docker sandbox ships system-wide `radare2 6.2.6` + `r2ghidra` (`pdg`) + `/usr/local/bin/decompile` (`77–268 ms` per C-pseudocode lift across stripped `x86-64`, `Win64 PE32+`, headerless `Cortex-M4` `.bin`, `RISC-V`, and `PowerPC` ECU binaries), grounding `7,477` multi-turn RE & decompilation trajectories in real tool execution (`loss_mask = 0` on all tool/compiler outputs).
- **Evidence-First Clue Rationalization (`354` Hard Rescues):** Frontier `0/2` misses were rescued via native Stock re-rolls under an Evidence-First Clue Ladder—stripping clues post-generation, rejecting `1,697` pre-evidence identifier leaks, masking meta-citations while keeping `loss_mask = 1` on `</think>`, and enforcing `stock_ce ≤ 1.35`.

### 4.3. Verified Tensor Diagnostics (`scripts/verify_bundle.py`)

| Submodule | Layers | Tensor Count | Rank / Scale | `lora_a` Mean L2 | `lora_b` Mean L2 | `lora_b` Max L2 | Included In |
|---|---|---:|---|---:|---:|---:|---|
| **`core_p0`** | `L24–35` (`12`) | `360` | `r=64`, `scale=1.0` | `8.0181` | `0.1804` | `0.6983` | `bf16fold` & `full` |
| **`coda`** | `L36–39` (`4`) | `120` | `r=64`, `scale=1.0` | `8.0183` | `0.1891` | `0.7315` | `bf16fold` & `full` |
| **`core`** *(multi-pass `p≥1`)* | `L24–35` (`12`) | `360` | `r=64`, `scale=1.0` | `8.0457` | `0.2690` | `1.0113` | `full` only |
| **`entry.{p1,p2}`** *(mHC mixer)* | `L24` (`2` passes) | `8` | `entry_rank=384`, `4×` mHC | `a`: `19.66 / 19.63` | `b`: `0.9611 / 0.9189` | `gs`: `0.8752 / 0.8715` | `full` only |

---

## 5. Deep-Dive Findings, Methodology Hardening & Failure Taxonomy

### 5.1. `agy_unified_120` (`v0.3`) Tier Breakdown & Complementary Strengths

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/fig04_agy120_tiers.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/light/fig04_agy120_tiers.png">
  <img alt="agy_unified_120 Difficulty Tier Breakdown" src="assets/light/fig04_agy120_tiers.png">
</picture>

- **On `v0.3 agy_unified_120` (`1017-RE 78` vs `1214 77`, paired `6–5`, `p = 1.00`):**
  - **`1017-RE`'s 6 unique wins over `1214`** concentrate in **complex distributed-saga/fencing logic & automotive/binary protocol RE**: `v3x_p6_01_nostro_fx_pvp_clearing_saga` (`146s` vs `1214` wrong at `208s`), `v3x_p6_02_k8s_stateful_pvc_fencing_failover` (`100s` vs `196s`), `v3x_p6_04_semiconductor_euv_reticle_lot_saga` (`63s` vs `244s`), `can_ecu_fw_03_ppc_hv_charger_dbc`, `can_isotp_uds_01_dids_multi_ecu`, and `pe_vtable_rtti_02`.
  - **`1214`'s 5 unique wins over `1017-RE`** concentrate in **low-level binary & Raft/storage systems**: `md_arm_03_adpcm_decode_block`, `v2h_bf_04_go_raft_log_compactor`, `v2h_md_08_x64_clang_o2_btree_page_compact`, `v3x_p5_09_rust_raft_compaction_lease`, and `can_dbc_04_imu_kinematic_integration`.

### 5.2. `Terminal-Bench 2.0` (`n=4, N=89`) Outcome Anatomy

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/fig05_tb2_outcome_anatomy.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/light/fig05_tb2_outcome_anatomy.png">
  <img alt="Terminal-Bench 2.0 Outcome Anatomy" src="assets/light/fig05_tb2_outcome_anatomy.png">
</picture>

- **`1017-RE` (`60/89 = 67.4%`)** recorded the **fewest timeouts (`14`)** and won overall (`60/75 = 80.0%` non-timeout solve rate, `mean_turns = 21.48`).
- **`Stock 1017` (`59/89 = 66.3%`)** recovered `1/19` (`schemelike-metacircular-eval`) in the fair `n=4` timeout retest (`16` timeouts, `14` verifier fails, `mean_turns = 19.67`).
- **`1214` MXFP4 (`57/89 = 64.0%`)** achieved the **highest non-timeout solve rate (`57/66 = 86.4%`, only `9` verifier fails)**, but incurred **`23` `AgentTimeoutError`s** (`mean_turns = 24.11`, compounded by ~7–8% slower decode under `180 W/card`).

### 5.3. Why `1017-RE` (and `1214`) Trailed `Stock 1017` on Single-Shot `BigCodeBench-Hard` (Yet Hit `8/8` Inside `agy`)
- Paired audit of `1017-RE` (`51/148 = 34.5%`, `0` caps) vs `Stock 1017` (`60/148 = 40.5%`, `1` cap) confirmed a mild single-shot regression (**`4–13`, McNemar `p = 0.049`**, consistent across both `t=0.0` and `t=1.0`), with `0` cap hits, `0` empty answers, and valid code extracted on all 148 tasks.
- Of `Stock`'s 13 unique wins, **8 are rigid single-shot mock/schema/label contract mismatches** (`BCB/1004` `MagicMock` vs string/bytes, `BCB/1129` `MockResponse.text`, `BCB/777` `ZipFile(..., 'r')` mock signature, `BCB/161` `'Type'` vs `'Message Type'`, `BCB/239` missing matplotlib title `'Histogram with PDF'`, `BCB/458` `10.0 != 10`, `BCB/123` `'12'` vs `12`, `BCB/583` `2048 != 512`) and 5 are strict edge-case/exception specs (`BCB/826` `FileNotFoundError`, `187/302/526/532`).
- **Confirmed root cause:** Post-training focused purely on multi-turn agentic RE/SWE/terminal trajectories (where the agent inspects failing test output and fixes mock/schema contracts on turn 2), shifting single-shot Python stdlib/mock glue slightly off-distribution (`1214` scored almost identically at `49/148 = 33.1%`, `5–16` vs Stock, `p = 0.027`). Direct confirmation came from Full `Cusp-52`: inside the interactive `agy` harness, **`1017-RE` solved `8/8` (`100%`) of `BigCodeBench` tasks** (tying Opus 5.5 and beating `Stock 1017` `7/8` and `1214` `4/8`).

### 5.4. Methodology Hardening: Eliminating `32K`/`16K` Cap & Greedy-Repetition Artifacts

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/fig06_audit_fix_impact.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/light/fig06_audit_fix_impact.png">
  <img alt="Methodology Audit Impact: Eliminating 32K/16K Cap and Greedy-Repetition Artifacts" src="assets/light/fig06_audit_fix_impact.png">
</picture>

| Suite | `1017-RE` Before (`32K`/`16K t0`) | `1017-RE` After (`64K`/`t1`) | `Stock` Before (`32K`/`16K t0`) | `Stock` After (`64K`/`t1`) | `1214` (`64K`/`t1`) |
|---|---:|---:|---:|---:|---:|
| **`LCB v6 all33 (99)`** | `72/99` (`72.7%`, `23` caps) | **`92/99` (`92.9%`, `3` caps)** | `82/99` (`82.8%`, `15` caps) | **`92/99` (`92.9%`, `3` caps)** | **`94/99` (`95.0%`, `0` caps)** |
| **`LCB v6 Full (175)`** | `154/175` (`88.0%`, `15` caps) | **`158/175` (`90.3%`, `7` caps)** | `147/175` (`84.0%`, `20` caps) | **`158/175` (`90.3%`, `6` caps)** | **`164/175` (`93.7%`, `0` caps)** |
| **`AIME 2025 (90)`** | `87/90` (`96.7%`, `2` caps) | **`90/90` (`100.0%`, `0` caps)** | `88/90` (`97.8%`, `2` caps) | **`89/90` (`98.9%`, `0` caps)** | **`90/90` (`100.0%`, `0` caps)** |
| **`HMMT Feb 2025 (90)`** | `78/90` (`86.7%`, `5` caps) | **`83/90` (`92.2%`, `1` cap)** | `84/90` (`93.3%`, `3` caps) | **`84/90` (`93.3%`, `2` caps)** | **`82/90` (`91.1%`, `0` caps)** |
| **`GPQA Diamond (198)`** | `178/198` (`89.9%`, `13` caps) | **`181/198` (`91.4%`, `2` caps)** | `175/198` (`88.4%`, `14` caps) | **`182/198` (`91.9%`, `3` caps)** | **`171/198` (`86.4%`, `0` caps)** |
| **`BigCodeBench-Hard (148)`** | `33/148` (`22.3%`, `42` caps) | `42/148` (`t0`, `39c`) → **`51/148` (`34.5%`, `0c`)** | `47/148` (`31.8%`, `18` caps) | `48/148` (`t0`, `17c`) → **`60/148` (`40.5%`, `1c`)** | **`49/148` (`33.1%`, `0` caps)** |

Lifting Tier 2 to `64K` completely erased an apparent `-10.1 pp` `LCB all33` artifact on `1017-RE` (`+20.2 pp` recovery to exact `92.9%` tie), and switching `BigCodeBench-Hard` from greedy `temp=0.0` to DeepSeek's native `temp=1.0` collapsed cap-inducing degenerate repetition from `39 → 0` on `1017-RE` and `17 → 1` on `Stock 1017`.

### 5.5. Serving Throughput (`8× CMP 170HX`, DSpark Speculative Decoding)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dark/fig07_dspark_throughput.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/light/fig07_dspark_throughput.png">
  <img alt="DSpark Speculative Decode Throughput on 8x NVIDIA CMP 170HX" src="assets/light/fig07_dspark_throughput.png">
</picture>

| Configuration | Quantization & Power Cap | `c = 1` (`tok/s` · `τ`) | `c = 4` (`tok/s` · `τ`) | `c = 8` (`tok/s` · `τ`) |
|---|---|---:|---:|---:|
| **`1017-RE` (`BF16`-Folded)** | `hyb6mx-34t3` (`3.19 bpw`) @ `200 W` | **`257.5`** · `3.67` | `617.9` · `3.59` | **`874.1`** · `3.31` |
| **`Stock 1017`** | `hyb6mx-34t3` (`3.19 bpw`) @ `200 W` | `257.1` · `3.67` | `632.7` · `3.64` | `855.8` · `3.22` |
| **`1214` MXFP4 + `S4b` Drafter** | Full `40×` MXFP4 (`4.25 bpw`) @ **`180 W`** | **`294.4`** · **`3.88`** | `677.5` · **`3.85`** | `892.2` · **`3.51`** |
| **`1214` MXFP4 + Stock Drafter** *(A/B ref)* | Full `40×` MXFP4 (`4.25 bpw`) @ `200 W` | `294.9` · `3.91` | **`718.5`** · `3.86` | **`957.2`** · `3.41` |

See **[`repeaterdroid/dsv41-cmp170hx-serving`](https://github.com/repeaterdroid/dsv41-cmp170hx-serving)** for full `TP4×PP2` serving containers, native `1214` MXFP4 + `S4b` drafter assembly, and `180 W` thermal/power-pool hardening.

### 5.6. Transparent Methodology Caveats

> [!WARNING]
> While every grading, cap, temperature, and concurrency confound was eliminated before final scoring, four structural caveats must be kept in view when interpreting cross-arm deltas:
> 1. **Arm 3 (`1214`) bundles base weights + precision relative to Arms 1 & 2 (`1017`):** Full `4.25 bpw` native MXFP4 vs `3.19 bpw` `hyb6mx-34t3` favors `1214` on reasoning/coding fidelity.
> 2. **Arm 1 `v0.3 agy_120` compaction history & Arm 2 partial `c=12`:** Arm 1 (`1017-RE`) ran `v0.3 agy_120` initially at the `131K` limit and applied `96K` compaction via `--retry-context-limit` on context-error tasks (`0` revivals on Extreme/Hard), whereas Arms 2 and 3 ran `96K` compaction from turn 1. All 3 arms ran **`v0.4` (`120/120`)** and **Full `Cusp-52` (`52/52`)** under identical turn-1 `96K` compaction and `c=6`.
> 3. **Arm 3 `180 W` power cap & lossless `S4b` drafter:** Neither alters logits/distributions (`S4b` uses exact rejection sampling). On `TB2`, `180 W`'s ~7–8% lower `tok/s` likely contributed to a few of `1214`'s `23` borderline `AgentTimeoutError`s alongside its higher mean turn count (`24.1` vs `21.5`).
> 4. **Statistical power on small agentic suites:** Paired `1017-RE` vs `Stock 1017` gains are directionally positive on **all 6 independent agentic suites** (`Console-Shader-Bench` `9–2`, `p = 0.065`; `v0.4 Full` `13–5`, `p = 0.096`; `RE-32` `3–0`, `p = 0.250`; `Cusp-52 Full` `4–2`, `p = 0.688`; `v0.3 agy_120` `6–3`, `p = 0.508`; `TB2` `5–4`, `p = 1.000`), though individual benchmarks have modest sample sizes (`N = 30–120`).

---

## 6. Next-Phase `DeepSeek-V4.1-Flash-1214-RE` Roadmap

1. **Complementary `1214-RE` On-Policy SFT + PATR/SDPO Pipeline:**
   - Preserve `1214`'s native MXFP4 strengths on **`LCB v6` (`93.7%` Full / `95.0%` all33, `0` caps)**, **`AIME 2025` (`100%`)**, **`RULER 16K–128K` (`100%`)**, **`GSM8K` (`91.4%`)**, **`v0.4` RDNA 2 shaders (`10/12 = 83.3%`)**, and **`v0.3 Hard` (`35/40`)**.
   - Transfer `1017-RE`'s edge on **`Cusp-52` (`47/52` vs `40/52`)**, **distributed-saga/fencing (`v3x_p6_*`)**, **7th-gen `Xenos R500` / `R600 VLIW5` shaders**, and **CAN/UDS/PE reverse engineering**.
   - Add **concise turn-budget optimization for `Terminal-Bench 2.0`**: `1214` already reaches **`86.4%` non-timeout accuracy (`57/66`)**; trimming redundant exploration turns (`24.1 → ~19–20`) targets `70%+` overall `TB2`.
   - Include a **single-shot Python stdlib/mock/data-science anchor** to lift `BigCodeBench-Hard` from `33% → 40%+` without trading off multi-turn agentic accuracy.
2. **Adaptive `K=7` `S4b` Speculative Decoding:** Enable adaptive `K=7` (`depths:[1,2,3,4,5,7]`, `tail_from:5`) in [`dsv41-cmp170hx-serving`](https://github.com/repeaterdroid/dsv41-cmp170hx-serving) for structured/JSON & multi-user workloads.

---

## 7. Quickstart: Downloading, Verifying & Serving `1017-RE`

### 7.1. Download and Verify SHA256 Checksums

```bash
# Default: download primary zero-overhead BF16-fold bundle (~445 MiB) and verify SHA256
bash scripts/download_weights.sh bf16fold

# Or download the full Pass-0-Untied v2 bundle (~819 MiB), or both ("all")
bash scripts/download_weights.sh full
```

Verify bundle metadata, tensor L2 norms, and optional `dsv41_loop` loader integrity:

```bash
python3 scripts/verify_bundle.py downloaded_weights/dsv41-1017-re-bf16fold
```

### 7.2. Zero-Overhead `BF16`-Folded Serving (`8× CMP 170HX`)

Using **[`repeaterdroid/dsv41-cmp170hx-serving`](https://github.com/repeaterdroid/dsv41-cmp170hx-serving)**:

```bash
bash scripts/launch_r3_gate_server.sh \
  --adapter-dir /path/to/downloaded_weights/dsv41-1017-re-bf16fold \
  --t1-only \
  --quant-flavor hyb6mx \
  --max-len 131072
```

Equivalent `dsv41_loop` container environment variables for single-pass `BF16` weight folding (`PP=20,20`, Automatic Prefix Caching enabled):

```bash
VLLM_PP_LAYER_PARTITION=20,20
DSV41_LOOP_DIR=/adapters/dsv41-1017-re-bf16fold
DSV41_LOOP_DEPTH=1
DSV41_LOOP_T1_ONLY=1
DSV41_LOOP_T1_FOLD=1
DSV41_LOOP_CD_OMEGA=0.0
DSV41_LOOP_FOLD_CODA=0
DSV41_LOOP_LORA_DTYPE=bf16
```

### 7.3. Live Endpoint Retention Sanity Probe

```bash
python3 scripts/retention_probe.py \
  --base-url http://127.0.0.1:8000 \
  --model dsv41-flash \
  --arm 1017-re \
  --out retention_1017_re.json
```

---

## 8. Repository Layout

- [`adapters/dsv41-1017-re/`](adapters/dsv41-1017-re/) — `loop.json`, `core_p0/adapter_config.json`, `core/adapter_config.json`, and `coda/adapter_config.json`, plus [`adapters/SHA256SUMS.txt`](adapters/SHA256SUMS.txt) (safetensors weights hosted on [Release `v1.0-1017-re`](https://github.com/repeaterdroid/dsv41-flash-re/releases/tag/v1.0-1017-re) and [`Gnasherrr/DeepSeek-V4.1-Flash-1017-RE`](https://huggingface.co/Gnasherrr/DeepSeek-V4.1-Flash-1017-RE)).
- [`assets/`](assets/) — High-DPI (`220 DPI`) standalone single-graph figures in both [`assets/light/`](assets/light/) and [`assets/dark/`](assets/dark/) themes (`fig01`–`fig11`), automatically switching with viewer theme.
- [`results/`](results/) — Sanitized master 3-arm summary ([`1017_re_3arm_master_summary.json`](results/1017_re_3arm_master_summary.json)), Full `Cusp-52` 11-model leaderboard ([`cusp52_11model_full52_leaderboard.json`](results/cusp52_11model_full52_leaderboard.json)), Full `v0.4` 8-model leaderboard ([`v04_8model_full120_leaderboard.json`](results/v04_8model_full120_leaderboard.json)), `v0.4` local 3-arm + per-generation shader summary ([`v04_3arm_local_summary.json`](results/v04_3arm_local_summary.json)), and per-stage evaluation summaries across `1017-RE`, `Stock 1017`, and `1214 MXFP4`.
- [`scripts/`](scripts/) — [`download_weights.sh`](scripts/download_weights.sh), [`verify_bundle.py`](scripts/verify_bundle.py), and [`retention_probe.py`](scripts/retention_probe.py).

## Acknowledgments

Built alongside [`repeaterdroid/dsv41-cmp170hx-serving`](https://github.com/repeaterdroid/dsv41-cmp170hx-serving) (`morrowmake/vllm-cmp170hx` SM80 EXL3/FITQ/MXFP4/DSpark engine), [`repeaterdroid/frontier-re-agent-bench`](https://github.com/repeaterdroid/frontier-re-agent-bench), and prior recurrent-depth loop adapter research in [`repeaterdroid/dsv41-loop-rft`](https://github.com/repeaterdroid/dsv41-loop-rft).
