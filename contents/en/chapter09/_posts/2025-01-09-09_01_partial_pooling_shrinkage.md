---
layout: post
title: "Lesson 9.1: Pooling, No-Pooling & Shrinkage (Partial Pooling)"
chapter: '09'
order: 1
owner: Nguyen Le Linh
lang: en
categories:
- chapter09
lesson_type: required
---

Suppose you evaluate heart-surgery recovery rates across 8 hospitals. Hospital G1 performed only 5 surgeries and succeeded in 4 (raw rate $$80\%$$), while Hospital G8 performed 120 surgeries with 59 successes ($$49.2\%$$). Is G1 truly nearly twice as skilled as G8, or is 80% mostly small-sample noise? **Hierarchical (Multilevel) Bayesian models** resolve this gracefully through **partial pooling** and **shrinkage**.

---

### Short Video: Shrinkage in Hierarchical Models

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/hierarchical-shrinkage.mp4"></video>
</div>

Motion-first visualization showing 8 groups shrinking toward the population mean $$\mu$$ as between-group spread $$\tau$$ varies—with smaller-sample groups pulled much more strongly than large-sample groups (Vietnamese narration).

---

## Learning Objectives

- Contrast **Complete Pooling**, **No Pooling**, and **Partial Pooling** for grouped data.
- Understand **hyperpriors** and **shrinkage**: why small or extreme groups shrink harder toward the population mean.
- Recognize how partial pooling improves out-of-sample predictive accuracy.

## Key Ideas: Two-Level Generative Structure

- **Observation level:** $$y_j \sim \operatorname{Binomial}(n_j, \theta_j)$$ for group $$j = 1, \dots, J$$.
- **Population level (adaptive prior):** $$\operatorname{logit}(\theta_j) \sim \mathcal{N}(\mu, \tau^2)$$.
- **Hyperpriors:** $$\mu \sim \mathcal{N}(0, 1.5),\ \tau \sim \operatorname{HalfNormal}(1)$$. As $$\tau \to 0$$ we recover complete pooling; as $$\tau \to \infty$$ we recover no pooling. All groups jointly inform $$\tau$$!

## 1. Worked Example: Shrinkage Across 8 Hospitals

In a Beta–Binomial hierarchy (Kruschke, Ch. 9) with population mean $$\mu = 0.50$$ and estimated concentration $$\kappa = 12$$, each group's posterior mean is a precision-weighted average:

$$\hat{\theta}_j = \frac{k_j + \kappa \mu}{n_j + \kappa} = \frac{n_j}{n_j + \kappa}\cdot \frac{k_j}{n_j} + \frac{\kappa}{n_j + \kappa}\cdot \mu.$$

- **Hospital G1 ($$n_1 = 5, k_1 = 4 \implies 80\%$$):** $$\hat{\theta}_1 = \frac{4 + 6}{5 + 12} \approx 58.8\%$$—shrunk by **21.2 percentage points** toward $$50\%$$.
- **Hospital G8 ($$n_8 = 120, k_8 = 59 \implies 49.2\%$$):** $$\hat{\theta}_8 = \frac{59 + 6}{120 + 12} \approx 49.24\%$$—barely moved because its own data dominate.

![Hierarchical Shrinkage across 8 groups]({{ site.baseurl }}/img/chapter_img/chapter09/partial_pooling_shrinkage.png)

*Figure 9.1. Arrows show shrinkage from raw group rates (red circles) to partial-pooling estimates (blue squares). Smaller groups shrink far more strongly.*

### Interactive: Explore Partial Pooling & Shrinkage

<div data-demo="pooling-explainer" data-data="schools" data-lang="en"></div>
<script src="{{ '/public/js/explainers/bayes-explainer.js' | relative_url }}"></script>

---

## Exercises

1. **Hand calculation:** With $$\mu = 0.50, \kappa = 12$$, compute the partial-pooling estimate for G2 ($$n_2 = 8, k_2 = 2$$) and compare it to $$\kappa = 40$$.
2. **Limiting cases:** Explain mathematically what happens to $$\hat{\theta}_j$$ as $$\tau \to 0$$ and as $$\tau \to \infty$$.
3. **Simulation study:** Simulate 20 groups with true $$\theta_j \sim \operatorname{Beta}(10, 10)$$ and $$n_j = 8$$ trials each; compare total MSE for no-pooling, complete-pooling, and partial-pooling estimators.
