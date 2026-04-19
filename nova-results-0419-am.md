# Nova Results — 0419-AM (CPU-only, GPU blocked)

**Background summary:**
- CNLSA-Bridge: r=0.3681 (weak) on synthetic frames — pixel noise vs VAE latent noise confound partially resolved
- Factor separability: FALSIFIED — CNLSA operates via uniform semantic compression, not factor-wise
- Nova-Idea-#2 (cross-encoder confound): confirmed with DINOv2 + pixel noise
- r²=0.37 for workshop paper — acceptable for methodology paper
- GPU BLOCKED, VM RAM 3.6GB, Sunday morning

---

## hypothesis

DINOv2 L2 drift and CLIP cosine similarity are negatively correlated on **natural frames** (real COCO images, no synthesis), confirming the confound is structural and not an artifact of synthetic frame generation.

---

## minimal_experiment

**Step 0 — Data setup (existing cached COCO val2017)**
```bash
COCO_DIR=/home/kas/.cache/huggingface/hub/datasets--merve--coco/snapshots/9e50abcdc1361852f34841af4939cbcd2d37c92f/val2017
```
100 COCO val2017 images, no augmentation, no synthesis. Just real images.

**Step 1 — Augmentation-free correlation on natural frames (10 min)**

Compute DINOv2 L2 and CLIP cosine similarity between **pairs of different real images** from the same COCO category:
- Sample 50 COCO categories × 2 distinct images each = 100 image pairs
- No synthetic perturbation, no pixel noise
- Measure: r(DINOv2_L2, CLIP_CS) across 100 pairs
- Baseline: synthetic frame experiment had r ≈ 0.57

```python
# Pseudocode — actual script at:
# /home/kas/.openclaw/workspace-domain/research/autonomous-research-window-0419-am/natural_frame_confound.py

import timm, open_clip, torch, numpy as np
from PIL import Image

# Load DINOv2-small (vit_small_patch14_dinov2, timm) and CLIP ViT-B/32
# Extract features for 200 real COCO images (100 pairs)
# For each pair (img_a, img_b):
#   dino_l2 = ||f_dino(img_a) - f_dino(img_b)||_2
#   clip_cs = cosine(f_clip(img_a), f_clip(img_b))
# Pearson r across 100 pairs
```

Expected runtime: ~5 min on CPU (100 pairs × 2 feature extractions = 200 total extractions)
- DINOv2 ViT-S/14: ~0.3s per image → 60s total
- CLIP ViT-B/32: ~0.2s per image → 40s total
- Total: ~2-3 minutes with batched processing

**Step 2 — Bootstrap significance test (5 min)**
- Bootstrap 1000 resamples of the Pearson r
- Report 95% CI and p-value
- Compare to synthetic frame result (r ≈ 0.57)

**Step 3 — Partial correlation with ImageNet probe (5 min)**
To test whether the correlation survives after accounting for image complexity:
- Use DINOv2 feature norm (||f_dino||) as a proxy for image complexity
- Compute partial r(DINOv2_L2, CLIP_CS | complexity)
- If the partial correlation is substantially lower than the marginal, the confound is complexity-driven
- If it survives, the correlation is structural (encoding differences between DINOv2 vs CLIP)

**Output:**
- JSON with r, p, CI, n=100 pairs
- Comparison table: natural vs synthetic frame correlation
- Bootstrap distribution plot (optional, matplotlib)

**Code path:** `/home/kas/.openclaw/workspace-domain/research/autonomous-research-window-0419-am/natural_frame_confound.py`

---

## failure_condition

**If r < 0.3 on natural frames (vs r ≈ 0.57 on synthetic):**
→ The cross-encoder correlation is an artifact of synthetic frame generation (pixel-space perturbations create spurious structure that DINOv2 and CLIP both capture). Natural image pairs don't exhibit this correlation.

→ Implication: All prior synthetic-frame results (CNLSA-Bridge, Idea D/E) may be confounded. The workshop paper's r²=0.37 may partially reflect synthetic frame artifacts rather than VAE-induced semantic drift.

→ This is actually a **publishable negative result**: the confound is real but synthetic-frame-specific, which matters for methodology validity.

**If r > 0.5 on natural frames:**
→ Confirmed: DINOv2 L2 and CLIP CS are structurally correlated regardless of frame type. The confound is fundamental, not an artifact.

→ Implication: Cross-encoder confound must be explicitly controlled in ALL downstream TrACE-Video experiments. Methodological fix needed.

**If r between 0.3 and 0.5:**
→ Partial confound. Natural frames show weaker but still significant correlation.

→ Implication: Synthetic frames amplify the effect by ~2x. Corrected estimates for real-world deployment are lower than lab results suggest.