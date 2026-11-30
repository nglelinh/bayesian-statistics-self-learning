---
layout: post
title: "Lesson 3.2: Laplace (Quadratic) Approximation"
chapter: '03'
order: 2
owner: Nguyen Le Linh
lang: en
categories:
- chapter03
lesson_type: required
---

Grid approximation works cleanly in one or two dimensions, but collapses exponentially when a model has 10 or 50 parameters. Before reaching for MCMC, statisticians—from Pierre-Simon Laplace in the 18th century to `quap()` in *Statistical Rethinking*—exploit a remarkable regularity: as sample size grows, the peak of most smooth posteriors looks like a **Gaussian bell curve**.

---

## Learning Objectives

- Derive the second-order Taylor expansion of $$\log p(\theta \mid y)$$ around the MAP estimate.
- Compute a Laplace approximation by hand for Beta–Binomial updating and compare it with the exact posterior.
- Identify when Laplace approximation fails (small samples, parameter boundaries, multimodality, funnel geometry).

## Key Ideas: Curvature Determines Uncertainty

- **Log-posterior curvature:** Let $$\ell(\theta) = \log p(\theta \mid y)$$. At the mode $$\hat{\theta}_{\text{MAP}}$$, $$\ell'(\hat{\theta}_{\text{MAP}}) = 0$$. The negative second derivative $$H = -\ell''(\hat{\theta}_{\text{MAP}})$$ measures how sharply peaked the posterior is; larger curvature means smaller posterior variance $$\sigma^2 \approx 1/H$$.
- **Quadratic approximation:**
  $$\log p(\theta \mid y) \approx \log p(\hat{\theta}_{\text{MAP}} \mid y) - \frac{1}{2} H (\theta - \hat{\theta}_{\text{MAP}})^2 \implies \theta \mid y \approx \mathcal{N}\!\left(\hat{\theta}_{\text{MAP}},\ H^{-1}\right).$$
- **Multivariate form:** For $$\boldsymbol{\theta} \in \mathbb{R}^d$$, $$\boldsymbol{\Sigma} = \left[-\nabla^2 \log p(\boldsymbol{\theta} \mid y)\big\vert_{\hat{\boldsymbol{\theta}}_{\text{MAP}}}\right]^{-1}$$.

## 1. Worked Example: Coin Flipping by Hand

Under a flat $$\operatorname{Beta}(1, 1)$$ prior with $$k = 6$$ heads in $$n = 9$$ tosses, the exact posterior is $$\operatorname{Beta}(7, 4)$$ with log-posterior (up to a constant):

$$\ell(\theta) = 6 \ln \theta + 3 \ln(1 - \theta).$$

1. **Find MAP:** $$\ell'(\theta) = \frac{6}{\theta} - \frac{3}{1-\theta} = 0 \implies \hat{\theta}_{\text{MAP}} = \frac{2}{3} \approx 0.667$$.
2. **Compute curvature:** $$H = -\ell''(2/3) = \frac{6}{(2/3)^2} + \frac{3}{(1/3)^2} = 13.5 + 27 = 40.5$$.
3. **Gaussian approximation:** $$\hat{\sigma} = 1/\sqrt{40.5} \approx 0.157 \implies \theta \mid y \approx \mathcal{N}(0.667,\ 0.157^2)$$.

![Laplace approximation vs exact Beta for n=9 and n=30]({{ site.baseurl }}/img/chapter_img/chapter03/laplace_approximation.png)

*Figure 3.2. At $$n=9$$ (left), the symmetric Gaussian spills slightly past $$\theta=1$$; at $$n=30$$ (right), the Laplace approximation closely matches the exact Beta density.*

## 2. Where Laplace Approximation Breaks Down

1. **Skewness and boundaries:** Constrained parameters ($$\sigma > 0$$, $$p \approx 0.01$$) can leak probability mass outside legal bounds.
2. **Multimodality:** A local quadratic expansion around one peak misses all other modes.
3. **Varying curvature (Neal's Funnel):** In hierarchical models (Chapter 9), curvature changes drastically across space, defeating any single Hessian matrix.

### Interactive: Compare Exact Grid Posterior with Smooth Shapes

<div data-demo="grid-explainer" data-lang="en" data-prior="flat" data-k="6" data-n="9" data-points="100"></div>
<script src="{{ '/public/js/explainers/bayes-explainer.js' | relative_url }}"></script>

---

## Exercises

1. **Gamma–Poisson by hand:** Given $$y_1, \dots, y_4 \sim \operatorname{Poisson}(\lambda)$$ with $$\sum y_i = 20$$ and prior $$\lambda \sim \operatorname{Gamma}(2, 1)$$, derive $$\hat{\lambda}_{\text{MAP}}$$ and the Laplace Gaussian approximation.
2. **Unconstrained transforms:** Explain why applying Laplace approximation to $$\phi = \operatorname{logit}(\theta)$$ and transforming back is far more accurate than approximating directly on $$\theta \in (0, 1)$$.
3. **Numerical Hessian in Python:** Use `scipy.optimize.minimize` to compute the MAP and inverse Hessian for a 1-predictor logistic regression on 30 simulated points.
