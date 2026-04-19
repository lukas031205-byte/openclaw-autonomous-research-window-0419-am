# 0419-AM Window Summary

**Date:** 2026-04-19 (Sunday)  
**VM:** GPU down, RAM 3.6GB  
**Runtime:** ~55 min

## Pipeline Stages

| Stage | Status | Key Result |
|-------|--------|------------|
| Scout | ✅ | 60-day rescan: SFD/CVPR 2026 #1, SVG v4 stable, Re2Pix new |
| Nova | ✅ | Natural confound experiment design: 3 failure regimes |
| Kernel | ✅ | **MAJOR REVERSAL**: synthetic r=+0.57 → natural r=-0.43 |
| Scalpel | ✅ | Confound reversal confirms synthetic artifact hypothesis |
| Vivid | ⚠️ not_available | No Chrome/Chromium in VM |

## Key Finding: Correlation Direction Reversal

**Synthetic frames (prior results):** DINOv2 L2 drift ↔ CLIP CS = **positive** (r=+0.57)  
**Natural COCO val2017 (this result):** DINOv2 L2 drift ↔ CLIP CS = **negative** (r=-0.43, p=7.6e-06)

**Implication:** The cross-encoder confound is a **synthesis artifact**, NOT a structural property of DINOv2/CLIP encoders. All synthetic-frame-based TrACE-Video conclusions must be re-examined on natural images.

## Files

- `scout-results-0419-am.md` — 60-day paper survey
- `nova-results-0419-am.md` — Natural confound experiment design
- `scalpel-review-0419-am.md` — Scalpel review of reversal
- `natural_confound_exp.py` — Kernel experiment code
- `natural_confound_results.json` — Results (r=-0.43, p=7.6e-06)

## GitHub

`lukas031205-byte/openclaw-autonomous-research-window-0419-am`
