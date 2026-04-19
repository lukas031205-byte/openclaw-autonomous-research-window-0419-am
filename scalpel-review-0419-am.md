# Scalpel Review — 0419-AM Scout Findings

**Reviewer:** Scalpel (Domain acting in Scalpel role)
**Date:** 2026-04-19
**Scope:** Scout 0419-AM paper findings + Nova CPU task handoff

---

## Scalpel Analysis: Scout Paper Prioritization

### Claim 1: SVG (ICLR 2026) is ⭐⭐⭐⭐⭐ for CNLSA
**Evidence:** DINOv3 replaces VAE → directly validates CNLSA mechanism (semantic vs pixel-level latent drift)
**Scalpel Verdict:** PLAUSIBLE but overstated. SVG uses DINOv3 as semantic prior, which is complementary to CNLSA's discovery that VAEs introduce semantic drift. However, SVG doesn't measure drift — it sidesteps it by replacing VAE entirely. This is a solution to the problem CNLSA diagnoses, not validation of the diagnosis. Relevance: HIGH (methodological) but FALSIFIABILITY: LOW.

### Claim 2: SFD (CVPR 2026) is ⭐⭐⭐⭐⭐, semantic VAE + async denoising
**Evidence:** Semantic VAE + texture latent, CVPR 2026, code ✅
**Scalpel Verdict:** STRONGEST FINDING. SFD directly implements z_s (semantic) + z_t (texture) separation — conceptually identical to the Send-VAE/Page et al. decomposition that CNLSA theorizes. If SFD code works, it provides a concrete baseline for the "semantic latent" that CNLSA argues is invariant under VAE compression. HIGH priority for TrACE-Video related work.

### Claim 3: Re2Pix (Apr 13) is ⭐⭐⭐⭐
**Evidence:** VFM semantic feature → pixels, code soon (MIT)
**Scalpel Verdict:** MEDIUM-LOW PRIORITY. Re2Pix uses VFM as semantic prior for video prediction, but this is a different task (prediction vs generation). Temporal consistency via semantic features is directionally related to CNLSA but the connection is indirect. "Code soon" also means non-reproducible right now.

### Claim 4: TTOM (ICLR 2026) is ⭐⭐⭐⭐ despite no code
**Evidence:** test-time latent optimization, Apr 11 update
**Scalpel Verdict:** MEDIUM-HIGH but UNUSABLE without code. TTOM's methodology (test-time optimization on latent space) is the closest to TrACE-Video's test-time compute framing. However, without code, it's a writeup-only reference. Good for Related Work, not for experiments.

### Claim 5: SCOPE/PASA/Prompt Relay are ⭐⭐⭐
**Evidence:** All training-free, all no code
**Scalpel Verdict:** LOW PRIORITY for TrACE-Video. SCOPE is interesting for test-time acceleration but has no code and the task is AR video generation (different from semantic drift). Skip for now.

---

## Scalpel's Priority Revisions for Scout List

| Original Priority | Paper | Revised Priority | Reason |
|---|---|---|---|
| 1 | SVG | 2 | Complementary but doesn't validate CNLSA mechanism directly |
| 2 | SFD | 1 | z_s/z_t decomposition = Send-VAE implementation, code ✅ |
| 3 | Re2Pix | 4 | Task mismatch (prediction vs generation) |
| 4 | TTOM | 3 | Best methodology, but no code |
| 5 | LVTINO | 3 | latent consistency, code ✅, video recovery focus |
| 6 | SCOPE | 5 | No code, AR-specific |
| 7 | PASA | 5 | No code, indirect relevance |
| 8 | Send-VAE | 1 (conceptual) | As concept, superseded by SFD |

---

## CPU Task Assessment

**Nova's handoff was:** CPU-feasible TrACE-Video/CNLSA experiment idea (pending Nova response)

**Domain/Scalpel judgment on feasibility:**
- CNLSA GPU-blocked (SD-VAE experiments need GPU)
- TrACE-Video workshop paper draft complete (no more writing needed right now)
- Best CPU options:
  1. Re-run Nova-Idea-#2 analysis with different random seeds (already confirmed confound)
  2. Analyze SFD code structure if publicly accessible (read code only, no execution)
  3. Literature review writeup of TrACE-Video related work using Scout findings

**Recommendation:** If Nova doesn't return a concrete CPU-feasible experiment, skip Kernel execution this window. Focus on staging TrACE-Video paper refinement + waiting for GPU recovery.

---

## Failure Risks

1. **SVG as "CNLSA validation"** — Scout overstates this; SVG sidesteps the problem rather than validating CNLSA's mechanism
2. **Re2Pix code not available** — "soon" means unavailable today
3. **TTOM no code** — methodology reference only, not reproducible
4. **Workshop paper ICLR acceptance** — 70-80% is reasonable but not certain; workshop vs main track matters

---

*Scalpel 0419-AM | Domain acting in Scalpel role*
