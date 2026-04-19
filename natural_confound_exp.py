#!/usr/bin/env python3
"""
Nova Natural Image Confound Verification Experiment
DINOv2 L2 drift vs CLIP cosine similarity correlation on COCO val2017
"""
import os
import json
import random
import numpy as np
from PIL import Image

# Paths
COCO_VAL2017 = "/home/kas/.cache/huggingface/hub/datasets--merve--coco/snapshots/9e50abcdc1361852f34841af4939cbcd2d37c92f/val2017"
OUT_JSON = "/home/kas/.openclaw/workspace-domain/research/autonomous-research-window-0419-am/natural_confound_results.json"

# Seeds
random.seed(42)
np.random.seed(42)

# Load image list
all_images = sorted([f for f in os.listdir(COCO_VAL2017) if f.endswith('.jpg')])
print(f"Total COCO val2017 images: {len(all_images)}")

# Sample 100 distinct images
sample_100 = random.sample(all_images, 100)
print(f"Sampled {len(sample_100)} distinct images")

# Sample 100 pairs (distinct images, without replacement pairing)
# Generate 100 unique pairs
used = set()
pairs = []
all_idx = list(range(100))
pair_idx = []
while len(pairs) < 100:
    a, b = random.sample(all_idx, 2)
    if (a, b) not in used and (b, a) not in used:
        used.add((a, b))
        pair_idx.append((a, b))
        pairs.append((sample_100[a], sample_100[b]))

print(f"Generated {len(pairs)} distinct image pairs")

# Load models
import torch
import timm
from torchvision import transforms
from PIL import Image

# DINOv2 ViT-S/14
print("Loading DINOv2 ViT-S/14...")
dino_model = timm.create_model('vit_small_patch14_dinov2', pretrained=True)
dino_model.eval()
dino_model = dino_model.cuda() if torch.cuda.is_available() else dino_model
dino_model = dino_model.cpu()  # force CPU for memory constraint
dino_model.eval()

# CLIP ViT-B/32 via open_clip
print("Loading CLIP ViT-B/32...")
import open_clip
clip_model, _, clip_preprocess = open_clip.create_model_and_transforms('ViT-B/32', pretrained='openai')
clip_model.eval()
clip_model = clip_model.cuda() if torch.cuda.is_available() else clip_model
clip_model = clip_model.cpu()  # force CPU
clip_model.eval()

# Image transforms
dino_transform = transforms.Compose([
    transforms.Resize(518),
    transforms.CenterCrop(518),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])

clip_transform = clip_preprocess

def load_and_preprocess_dino(path):
    img = Image.open(path).convert('RGB')
    return dino_transform(img)

def load_and_preprocess_clip(path):
    return clip_transform(Image.open(path).convert('RGB'))

# Extract features in batches for memory efficiency
def extract_dino_one_by_one(image_paths):
    """Extract DINOv2 features one image at a time for memory efficiency."""
    features = []
    with torch.no_grad():
        for i, path in enumerate(image_paths):
            if i % 20 == 0:
                print(f"  DINOv2: processing {i}/{len(image_paths)}...", flush=True)
            tensor = load_and_preprocess_dino(path).unsqueeze(0)
            feat = dino_model(tensor)
            feat = feat / feat.norm(dim=-1, keepdim=True)
            features.append(feat.squeeze(0))
            del tensor, feat
    return torch.stack(features, dim=0)

def extract_clip_one_by_one(image_paths):
    """Extract CLIP features one image at a time for memory efficiency."""
    features = []
    with torch.no_grad():
        for i, path in enumerate(image_paths):
            if i % 20 == 0:
                print(f"  CLIP: processing {i}/{len(image_paths)}...", flush=True)
            tensor = load_and_preprocess_clip(path).unsqueeze(0)
            feat = clip_model.encode_image(tensor)
            feat = feat / feat.norm(dim=-1, keepdim=True)
            features.append(feat.squeeze(0).float())
            del tensor, feat
    return torch.stack(features, dim=0)

print("Extracting DINOv2 features for all 100 sampled images...")
all_img_paths = [os.path.join(COCO_VAL2017, img) for img in sample_100]
dino_feats = extract_dino_one_by_one(all_img_paths)
print(f"DINOv2 features shape: {dino_feats.shape}")

print("Extracting CLIP features for all 100 sampled images...")
clip_feats = extract_clip_one_by_one(all_img_paths)
print(f"CLIP features shape: {clip_feats.shape}")

# Compute per-pair metrics
dino_l2_list = []
clip_cs_list = []

for a_idx, b_idx in pair_idx:
    # DINOv2 L2 distance
    dino_diff = dino_feats[a_idx] - dino_feats[b_idx]
    dino_l2 = torch.norm(dino_diff).item()
    dino_l2_list.append(dino_l2)

    # CLIP cosine similarity
    clip_cs = torch.dot(clip_feats[a_idx], clip_feats[b_idx]).item()
    clip_cs_list.append(clip_cs)

dino_l2_arr = np.array(dino_l2_list)
clip_cs_arr = np.array(clip_cs_list)

print(f"DINO L2 range: [{dino_l2_arr.min():.4f}, {dino_l2_arr.max():.4f}]")
print(f"CLIP CS range: [{clip_cs_arr.min():.4f}, {clip_cs_arr.max():.4f}]")

# Pearson correlation
from scipy import stats

r, p_value = stats.pearsonr(dino_l2_arr, clip_cs_arr)
print(f"Pearson r = {r:.6f}, p = {p_value:.6e}")

# Bootstrap 1000 resamples for 95% CI
n_bootstrap = 1000
n_pairs = len(dino_l2_arr)
boot_r = []

for _ in range(n_bootstrap):
    idx = np.random.choice(n_pairs, size=n_pairs, replace=True)
    r_boot, _ = stats.pearsonr(dino_l2_arr[idx], clip_cs_arr[idx])
    boot_r.append(r_boot)

boot_r = np.array(boot_r)
ci_lower = np.percentile(boot_r, 2.5)
ci_upper = np.percentile(boot_r, 97.5)

print(f"Bootstrap 95% CI: [{ci_lower:.6f}, {ci_upper:.6f}]")
print(f"Bootstrap r mean: {boot_r.mean():.6f}, std: {boot_r.std():.6f}")

# Comparison to synthetic
synthetic_r = 0.57
delta = r - synthetic_r

if r > 0.4 and ci_lower > 0:
    interpretation = f"CONFIRMED: Natural image r={r:.4f} is moderate-positive, consistent with synthetic r≈0.57. The DINOv2-CLIP drift correlation generalizes to natural images."
elif r > 0.2:
    interpretation = f"WEAKLY CONSISTENT: Natural r={r:.4f} is positive but weaker than synthetic r≈0.57. The confound effect is present but attenuated in natural images."
elif r < 0:
    interpretation = f"CONTRADICTS: Natural r={r:.4f} is negative, opposite to synthetic r≈0.57. The confound does NOT generalize."
else:
    interpretation = f"INCONCLUSIVE: Natural r={r:.4f} near zero, no clear confound pattern in natural images."

result = {
    "r": round(float(r), 6),
    "p_value": float(p_value),
    "ci_95": [round(float(ci_lower), 6), round(float(ci_upper), 6)],
    "n_pairs": 100,
    "synthetic_r": 0.57,
    "delta_vs_synthetic": round(float(delta), 6),
    "interpretation": interpretation,
    "bootstrap_n": 1000,
    "dino_l2_mean": round(float(dino_l2_arr.mean()), 6),
    "dino_l2_std": round(float(dino_l2_arr.std()), 6),
    "clip_cs_mean": round(float(clip_cs_arr.mean()), 6),
    "clip_cs_std": round(float(clip_cs_arr.std()), 6),
    "model_dino": "vit_small_patch14_dinov2 (timm)",
    "model_clip": "ViT-B/32 (open_clip)",
    "dataset": "COCO val2017 (100 sampled images, 100 random pairs)",
    "seed": 42,
    "status": "success"
}

with open(OUT_JSON, 'w') as f:
    json.dump(result, f, indent=2)

print(f"\nResults written to {OUT_JSON}")
print(json.dumps(result, indent=2))