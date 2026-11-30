---
layout: post
title: "Lesson 10.2: Bayesian Mixture Models & Latent Clusters"
chapter: '10'
order: 2
owner: Nguyen Le Linh
lang: en
categories:
- chapter10
lesson_type: required
---

Server latencies or biological measurements from mixed subpopulations often exhibit **two or more peaks** that no single Gaussian can fit. **Bayesian Mixture Models** represent such data as a weighted blend of $$K$$ component distributions, each datum carrying a **latent cluster indicator** $$z_i \in \{1, \dots, K\}$$.

---

## Learning Objectives

- Write the generative Gaussian Mixture Model (GMM) with a Dirichlet prior on mixing weights $$\boldsymbol{\pi}$$.
- Compute posterior cluster membership probabilities (responsibilities) via Bayes' theorem.
- Prevent **label switching** in MCMC using ordered parameter constraints.

## Key Ideas: Marginalization & Label Switching

- **Marginalized likelihood (HMC-friendly):**
  $$p(y_i \mid \boldsymbol{\pi}, \boldsymbol{\mu}, \boldsymbol{\sigma}) = \sum_{k=1}^{K} \pi_k\,\mathcal{N}(y_i \mid \mu_k, \sigma_k^2), \qquad \boldsymbol{\pi} \sim \operatorname{Dirichlet}(\boldsymbol{\alpha}).$$
- **Label switching:** Swapping component 1 and component 2 leaves the likelihood unchanged! Enforcing `transform=pm.distributions.transforms.ordered` on $$\mu_1 < \dots < \mu_K$$ breaks this symmetry cleanly.

![Two-Component Gaussian Mixture Model]({{ site.baseurl }}/img/chapter_img/chapter10/mixture_model.png)

*Figure 10.2. Two-component Gaussian mixture: 40% $$\mathcal{N}(0.5, 1.0^2)$$ and 60% $$\mathcal{N}(5.0, 1.3^2)$$.*

## 1. Worked Example: Responsibility Calculation

At $$y = 2.5$$ in Figure 10.2:
- Weighted density 1: $$0.4 \times \mathcal{N}(2.5 \mid 0.5, 1^2) \approx 0.0216$$.
- Weighted density 2: $$0.6 \times \mathcal{N}(2.5 \mid 5.0, 1.3^2) \approx 0.0290$$.
- Posterior responsibility: $$P(z = 2 \mid y = 2.5) = \frac{0.0290}{0.0216 + 0.0290} \approx 57.3\%$$.

```python
import pymc as pm

with pm.Model() as gmm:
    w = pm.Dirichlet("w", a=[2.0, 2.0])
    mu = pm.Normal("mu", mu=[0.0, 5.0], sigma=2.0, shape=2,
                   transform=pm.distributions.transforms.ordered)
    sigma = pm.HalfNormal("sigma", sigma=2.0, shape=2)
    y_obs = pm.NormalMixture("y_obs", w=w, mu=mu, sigma=sigma, observed=y_data)
    idata = pm.sample(2000, tune=1000, random_seed=42)
```

---

## Exercises

1. **Responsibilities:** Compute $$P(z = 1 \mid y = 1.0)$$ and $$P(z = 1 \mid y = 4.0)$$ for the mixture in Figure 10.2.
2. **Robust mixture priors:** Show that a mixture of conjugate Beta priors yields a mixture of Beta posteriors and explain why it protects against prior–data conflict.
3. **Selecting $$K$$:** Compare $$K=2$$ vs. $$K=3$$ GMMs on simulated data using ArviZ PSIS-LOO.
