# Scout Results — 0419 AM Arxiv Daily + 60天 Rescan

**Scout 任务执行时间：** 2026-04-19 10:44 CST
**搜索范围：** cs.CV/cs.LG/cs.AI，Apr 9–18 2026 新提交 + 重点方向 60天 window
**策略：** 默认找有代码的论文；无代码降优先级

---

## 一、60天重点方向 Rescan（SVG / LVTINO / TTOM / SFD / Send-VAE）

### ⭐⭐⭐⭐⭐ SVG — Latent Diffusion Model without Variational Autoencoder
- **论文：** [arXiv:2510.15301](https://arxiv.org/abs/2510.15301) | ICLR 2026
- **代码：** [GitHub ✅](https://github.com/shiml20/SVG) + [Project Page](https://howlin-wang.github.io/svg/)
- **Rescan 状态：** v4 (2026-03-02)；代码正常，project page 可用；**无新版本**
- **Relevance：** SVG 用 DINOv3 自监督特征替代 VAE，直接在语义 latent space 训练 diffusion——这正是 CNLSA 机制的强力佐证（语义 latent vs 像素级 VAE latent 的 drift 对比）；是 TrACE-Video 论文的核心对比基准之一
- **备注：** SVG 的 semantic latent space 和 CNLSA 的 "semantic drift" 概念高度对齐，建议作为 Related Work 核心引用

### ⭐⭐⭐⭐⭐ SFD — Semantics Lead the Way: Asynchronous Latent Diffusion
- **论文：** [arXiv:2512.04926](https://arxiv.org/abs/2512.04926) | CVPR 2026
- **代码：** [GitHub ✅](https://github.com/yuemingPAN/SFD) + [HuggingFace](https://huggingface.co/YuemingPan/SFD)
- **Rescan 状态：** 新确认代码已公开；**无新版本**
- **Relevance：** SFD 提出 Semantic VAE，用 semantic latent + texture latent 做异步去噪——同样指向 semantic vs texture 分离是 latent space 的核心结构；与 Send-VAE/Page et al. 的 VFM-aligned Send-VAE 方向一致
- **备注：** CVPR 2026，semantic-first 生成范式，与 TrACE-Video 的 CNLSA 有共同语义层意识

### ⭐⭐⭐⭐ LVTINO — LAtent Video consisTency INverse sOlver
- **论文：** [arXiv:2510.01339](https://arxiv.org/abs/2510.01339) | ICLR 2026
- **代码：** [GitHub ✅](https://github.com/LATINO-PRO/LVTINO)
- **Rescan 状态：** v2 (2026-03-02)；代码正常；**无新版本**
- **Relevance：** LVTINO 在视频恢复任务中用 VCM (Video Consistency Model) 作为 latent prior；其 latent consistency 机制与 CNLSA 的 latent semantic alignment 有方法论关联
- **备注：** 主要针对视频恢复，但 latent consistency 的思路对 test-time adaptation 有参考价值

### ⭐⭐⭐⭐ TTOM — Test-Time Optimization and Memorization for Compositional Video Generation
- **论文：** [arXiv:2510.07940](https://arxiv.org/abs/2510.07940) | ICLR 2026
- **代码：** ❌ 无公开代码（project page: [ttom-t2v.github.io](https://ttom-t2v.github.io/)）
- **Rescan 状态：** v2 (2026-04-11)；**Apr 11 有更新**（last modified 字段更新）
- **Relevance：** TTOM 是纯 test-time optimization 工作，用 latent memory 机制在推理时优化 compositional alignment；与 TrACE-Video 的 test-time compute 方向直接相关
- **备注：** 无代码是主要遗憾；但方法论（test-time latent optimization）值得 TrACE-Video 重点关注

### ⭐⭐⭐ Send-VAE（类）— VFM-Aligned Semantic-Disentangled VAE
- **论文：** Page et al. (9 Jan 2026)；Send-VAE 是概念类别（非单篇论文）
- **代码：** 概念验证代码见 [Semantic-VAE @ GitHub](https://github.com/ZhikangNiu/Semantic-VAE)（非同一作者，可能不匹配）
- **Rescan 状态：** Send-VAE 作为概念类别的最新实现为 SFD (CVPR 2026)；另见 SemanticGen (2512.20619) 在 semantic space 生成
- **Relevance：** Send-VAE 的核心思想（z_s semantic + z_u nuisance 分解）与 CNLSA 的 semantic/nuisance drift 高度对齐；是 TrACE-Video 的直接理论先驱

---

## 二、Arxiv 新提交（Apr 9–18, 2026）

### ⭐⭐⭐⭐⭐ Re2Pix — Representations Before Pixels
- **论文：** [arXiv:2604.11707](https://arxiv.org/abs/2604.11707) | 2026-04-13 提交
- **代码：** [GitHub ✅](https://github.com/Sta8is/Re2Pix)（MIT license；代码 soon 状态）
- **Relevance：** VFM (DINOv2/VIT) semantic feature prediction → pixel synthesis 两阶段视频预测；用 semantic 表征指导 temporal consistency，与 TrACE-Video 的 semantic alignment 目标高度相关
- **备注：** 代码确认，但还在 "will be released soon" 状态

### ⭐⭐⭐⭐ SCOPE — Not All Frames Deserve Full Computation
- **论文：** [arXiv:2604.02979](https://arxiv.org/abs/2604.02979) | 2026-04-03 提交
- **代码：** ❌ 未找到
- **Relevance：** 训练-free autoregressive video diffusion 加速框架（cache/predict/recompute 三模态调度）；MAGI-1 和 SkyReels-V2 上 4.73x 加速；与 test-time compute 方向相关
- **备注：** 无代码，且 Apr 3 提交，接近扫描窗口边界

### ⭐⭐⭐⭐ Long-term Motion Embeddings for Kinematics
- **论文：** [arXiv:2604.11737](https://arxiv.org/abs/2604.11737) | 2026-04-13 提交
- **代码：** [GitHub ✅](https://github.com/compvis/long-term-motion)（project page: compvis.github.io/long-term-motion）
- **Relevance：** 学习长期运动 latent trajectory space；对理解视频生成中 temporal semantic drift 有辅助价值
- **备注：** 主攻运动规划，非视频生成，但 latent trajectory 表征方法值得参考

### ⭐⭐⭐ LumiVid — HDR Video Generation via Latent Alignment
- **论文：** [arXiv:2604.11788](https://arxiv.org/abs/2604.11788) | 2026-04-13 提交
- **代码：** ❌（project page: HDR-LumiVid.github.io；无 GitHub）
- **Relevance：** LogC3 编码 + VAE latent alignment for HDR video；latent space alignment 思路与 CNLSA 有一定关联
- **备注：** 无代码降级；HDR-specific，价值有限

### ⭐⭐⭐⭐ PASA — Precision-Allocated Sparse Attention for Smooth Video Generation
- **论文：** [arXiv:2604.12219](https://arxiv.org/abs/2604.12219) | 2026-04-14 提交
- **代码：** ❌ 未找到
- **Relevance：** 训练-free 稀疏注意力框架，解决 video DiT 中 temporal stability vs 稀疏注意力的矛盾；curvature-aware dynamic budgeting 对理解视频 diffusion 中的 temporal drift 有帮助
- **备注：** 训练-free 但无代码

### ⭐⭐⭐ Prompt Relay — Inference-Time Temporal Control
- **论文：** [arXiv:2604.10030](https://arxiv.org/abs/2604.10030) | 2026-04-11 提交
- **代码：** ❌ 未找到
- **Relevance：** Plug-and-play inference-time temporal control，无需架构改动；直接服务于 test-time compute 方向
- **备注：** 无代码；类似 TTOM 但更轻量

### ⭐⭐ Phantom — Physics-Infused Video Generation
- **论文：** [arXiv:2604.08503](https://arxiv.org/abs/2604.08503) | CVPR 2026 | 2026-04-09 提交
- **代码：** ❌
- **Relevance：** Physics-aware video representation + joint modeling of visual + latent physical dynamics；对 TrACE-Video 意义有限
- **备注：** 无代码，且方向偏离

### ⭐⭐ RTR-DiT — Streaming Video Stylization
- **论文：** [arXiv:2604.13509](https://arxiv.org/abs/2604.13509) | 2026-04-15 提交
- **代码：** ❌
- **Relevance：** Autoregressive DiT for streaming video stylization；与 test-time compute 有间接关系
- **备注：** 无代码，且方向偏离（stylization 非 generation）

---

## 三、汇总建议

### TrACE-Video / CNLSA 最值得关注（优先级排序）

| # | 论文 | 会议 | 代码 | 优先级 | 核心理由 |
|---|------|------|------|--------|---------|
| 1 | **SVG** | ICLR 2026 | ✅ | ⭐⭐⭐⭐⭐ | DINOv3 替代 VAE，直接验证 CNLSA 机制 |
| 2 | **SFD** | CVPR 2026 | ✅ | ⭐⭐⭐⭐⭐ | Semantic VAE + 异步去噪，与 Send-VAE 方向一致 |
| 3 | **Re2Pix** | arxiv 2026 | ✅(soon) | ⭐⭐⭐⭐ | VFM semantic → pixels，semantic consistency 机制 |
| 4 | **TTOM** | ICLR 2026 | ❌ | ⭐⭐⭐⭐ | test-time latent optimization，方法论直接相关 |
| 5 | **LVTINO** | ICLR 2026 | ✅ | ⭐⭐⭐⭐ | latent video consistency inverse solver |
| 6 | **SCOPE** | arxiv 2026 | ❌ | ⭐⭐⭐ | test-time compute for AR video，4.73x 加速 |
| 7 | **PASA** | arxiv 2026 | ❌ | ⭐⭐⭐ | sparse attention 训练-free，temporal stability |
| 8 | **Send-VAE类** | Jan 2026 | ❌ | ⭐⭐⭐ | z_s/z_u 分解概念，CNLSA 理论先驱 |

### 60天 Window 结论
- **SVG / SFD**：持续高度相关，SVG 代码稳定，SFD 新代码已发
- **LVTINO**：v2 无重大更新，方法偏视频恢复但思路可用
- **TTOM**：Apr 11 有小更新，无代码是主要障碍
- **Send-VAE**：作为概念类别，最新实现为 SFD；无独立新论文
- **新发现**：Re2Pix 是 semantic-guided video prediction 的有代码新工作，值得 CNLSA 对比

---
*Scout 0419-AM | 模型：MiniMax-M2.7 | 搜索：Tavily + arxiv.org*
