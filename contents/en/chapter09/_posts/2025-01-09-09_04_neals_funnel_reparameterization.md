---
layout: post
title: "Lesson 9.4: Neal's Funnel & Centered vs. Non-Centered Reparameterization"
chapter: '09'
order: 4
owner: Nguyen Le Linh
lang: en
categories:
- chapter09
lesson_type: required
---

You write a clean hierarchical model in PyMC, hit `pm.sample()`, and suddenly see **87 divergences** and $$\hat{R} = 1.15$$. Neither your data nor your math is wrong—you have met **Neal's Funnel**, the most famous geometric trap in HMC/NUTS sampling of multilevel models.

---

## Learning Objectives

- Diagnose why **Neal's Funnel** causes HMC divergences when group-level scale $$\tau$$ approaches 0.
- Switch cleanly between **Centered** and **Non-Centered** parameterizations without changing the statistical model.
- Know when each parameterization excels (small vs. large per-group sample sizes).

## Key Ideas: Same Model, Different Sampling Geometry

- **Centered:** $$\theta_j \sim \mathcal{N}(\mu, \tau^2)$$. As $$\tau \to 0$$, the posterior pinches into an exponentially narrow neck that breaks fixed-step-size Leapfrog integration.
- **Non-Centered:** Sample standard normal offsets $$z_j \sim \mathcal{N}(0, 1)$$ and define $$\theta_j = \mu + \tau z_j$$ deterministically. The mathematical distribution of $$\theta_j$$ is identical, but the sampler explores a smooth, isotropic Gaussian cloud!

![Neal's Funnel Centered vs Non-Centered]({{ site.baseurl }}/img/chapter_img/chapter09/neals_funnel.png)

*Figure 9.4. Left: centered parameterization creates a narrow funnel neck for small $$\tau$$. Right: non-centered parameterization yields clean, divergence-free geometry.*

## 1. Worked Example: Eight Schools in PyMC

```python
import pymc as pm

y = [28, 8, -3, 7, -1, 1, 18, 12]
sigma_y = [15, 10, 16, 11, 9, 11, 10, 18]

with pm.Model() as eight_schools_nc:
    mu = pm.Normal("mu", mu=0, sigma=5)
    tau = pm.HalfCauchy("tau", beta=5)
    z = pm.Normal("z", mu=0, sigma=1, shape=8)
    theta = pm.Deterministic("theta", mu + tau * z)

    obs = pm.Normal("obs", mu=theta, sigma=sigma_y, observed=y)
    idata = pm.sample(2000, tune=1000, target_accept=0.95, random_seed=42)
```

---

## Exercises

1. **Reproduce and fix:** Run the Eight Schools model with both centered and non-centered parameterizations and compare divergences, $$\hat{R}$$, and `ess_bulk` for `tau`.
2. **Distributional equivalence:** Prove that if $$z \sim \mathcal{N}(0, 1)$$ independently of $$(\mu, \tau)$$, then $$\theta = \mu + \tau z \mid \mu, \tau \sim \mathcal{N}(\mu, \tau^2)$$.
3. **Multivariate extension:** Write the non-centered form for varying slopes using a standard normal matrix $$Z$$ multiplied by the Cholesky factor `chol`.
