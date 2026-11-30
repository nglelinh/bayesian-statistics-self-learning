---
layout: post
title: "Lesson 3.1: Sampling the Imaginary & Credible Intervals (HDI vs. ETI)"
chapter: '03'
order: 1
owner: Nguyen Le Linh
lang: en
categories:
- chapter03
lesson_type: required
---

When a clinician says a positive test implies a 0.16 probability of disease, most patients struggle to calibrate that number. Reframed as natural frequencies—*out of 1,000 people who test positive, only about 160 actually have the disease*—intuition clicks immediately. That is Richard McElreath's **Sampling the Imaginary** philosophy: instead of wrestling with intractable posterior integrals over $$p(\theta \mid y)$$, draw thousands of samples $$\theta^{(1)}, \dots, \theta^{(S)}$$ from the posterior and turn every probability question into **counting**.

---

## Learning Objectives

- Convert posterior expectations, interval probabilities, and nonlinear transformations into simple sample averages and counts.
- Distinguish the **Highest Density Interval (HDI / HPDI)** from the **Equal-Tailed Interval (ETI)** on skewed posteriors.
- Connect point estimates (mean, median, MAP) to their corresponding decision-theoretic loss functions.

## Key Ideas: From Integrals to Counting

- **Monte Carlo expectation:** For any function $$g(\theta)$$, $$\mathbb{E}[g(\theta) \mid y] = \int g(\theta) p(\theta \mid y)\,d\theta \approx \frac{1}{S}\sum_{s=1}^S g(\theta^{(s)})$$.
- **Event probability by counting:** $$P(\theta > c \mid y) \approx \frac{1}{S}\sum_{s=1}^S \mathbb{I}(\theta^{(s)} > c)$$.
- **Credible intervals:** Unlike frequentist confidence intervals, a 95% credible interval directly states that—given the observed data and model—the parameter lies inside the interval with 95% posterior probability.

## 1. HDI vs. ETI on Skewed Distributions

Consider the right-skewed posterior $$\theta \mid y \sim \operatorname{Beta}(2, 10)$$ (e.g., 1 success in 10 trials under a flat $$\operatorname{Beta}(1, 1)$$ prior).

![95% ETI vs 95% HDI on skewed Beta(2,10)]({{ site.baseurl }}/img/chapter_img/chapter03/hdi_vs_eti.png)

*Figure 3.1. On a skewed $$\operatorname{Beta}(2, 10)$$ posterior, the 95% ETI trims 2.5% from each tail—producing a wider interval that excludes high-density values near 0—whereas the 95% HDI is the narrowest interval containing 95% of the mass.*

- **Equal-Tailed Interval (95% ETI):** The 2.5th and 97.5th percentiles give $$[0.023,\ 0.413]$$ (width $$0.390$$).
- **Highest Density Interval (95% HDI):** The **narrowest** interval spanning 95% probability mass so every point inside has higher density than every point outside (Kruschke, *Doing Bayesian Data Analysis*). Here the 95% HDI is $$[0.005,\ 0.365]$$ (width $$0.360$$).

### Worked Example: Summarizing Posterior Samples in Python

```python
import numpy as np

rng = np.random.default_rng(42)
samples = rng.beta(2, 10, size=20_000)

p_below_20 = np.mean(samples < 0.20)          # ~ 0.678
eti_95 = np.quantile(samples, [0.025, 0.975])

s_sorted = np.sort(samples)
m = int(np.ceil(0.95 * len(s_sorted)))
i_min = np.argmin(s_sorted[m:] - s_sorted[:-m])
hdi_95 = (s_sorted[i_min], s_sorted[i_min + m])
print(f"P(theta < 0.20) = {p_below_20:.3f}, ETI = {eti_95.round(3)}, HDI = ({hdi_95[0]:.3f}, {hdi_95[1]:.3f})")
```

## 2. Loss Functions and Point Estimates

| Loss Function | Formula $$L(\theta, \hat{\theta})$$ | Bayes-Optimal Point Estimate |
|---|---|---|
| Squared error | $$(\theta - \hat{\theta})^2$$ | **Posterior Mean** $$\mathbb{E}[\theta \mid y]$$ |
| Absolute error | $$\vert \theta - \hat{\theta} \vert$$ | **Posterior Median** |
| 0–1 loss | $$\mathbb{I}(\theta \neq \hat{\theta})$$ | **MAP (Posterior Mode)** |

### Interactive: Confidence vs. Credible Intervals

<div data-demo="interval-explainer" data-lang="en"></div>
<script src="{{ '/public/js/explainers/bayes-explainer.js' | relative_url }}"></script>

## 3. Posterior Predictive Sampling

To predict new data $$\tilde{y}$$ without solving $$\int p(\tilde{y} \mid \theta) p(\theta \mid y)\,d\theta$$ analytically, draw $$\tilde{y}^{(s)} \sim p(\tilde{y} \mid \theta^{(s)})$$ for every posterior sample $$\theta^{(s)}$$. This automatically propagates both **parameter uncertainty** and **observation noise**.

---

## Exercises

1. **Analytical vs. Monte Carlo:** For $$\theta \mid y \sim \operatorname{Beta}(1, 5)$$, compute $$P(\theta < 0.3 \mid y)$$ analytically, then verify with $$10^4$$ NumPy draws.
2. **HDI boundary behavior:** Explain why the lower endpoint of the 95% HDI for $$\operatorname{Beta}(1, 5)$$ is exactly $$0$$ while the 95% ETI lower endpoint is strictly positive.
3. **Asymmetric loss:** Suppose overestimation costs 3× as much as underestimation. Use posterior draws from $$\operatorname{Beta}(2, 10)$$ to find the optimal point estimate $$\hat{\theta}$$ numerically.
