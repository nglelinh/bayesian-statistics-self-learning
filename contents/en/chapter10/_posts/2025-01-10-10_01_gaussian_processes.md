---
layout: post
title: "Lesson 10.1: Gaussian Processes & Covariance Kernels"
chapter: '10'
order: 1
owner: Nguyen Le Linh
lang: en
categories:
- chapter10
lesson_type: required
---

In parametric linear or polynomial regression, we place a prior over finitely many coefficients $$\beta_0, \dots, \beta_p$$, forcing the curve into a rigid template. What if we instead place a prior **directly over entire smooth functions $$f(x)$$**? That is the elegance of a **Gaussian Process (GP)**: a nonparametric Bayesian model that bends flexibly through observed data while widening its uncertainty bands wherever data are scarce.

---

## Learning Objectives

- Understand a Gaussian Process as an infinite-dimensional generalization of the multivariate normal distribution.
- Interpret covariance **kernels** (RBF, Matérn, Periodic) and their hyperparameters $$\ell$$ (length-scale) and $$\sigma_f$$ (amplitude).
- Compute the closed-form GP posterior mean and variance at a new query point $$x_*$$ by hand.

## Key Ideas: Kernels Encode Function Shape

- **Definition:** $$f(x) \sim \mathcal{GP}(m(x), k(x, x'))$$ means any finite vector $$(f(x_1), \dots, f(x_n))^T$$ is multivariate normal with covariance $$K_{ij} = k(x_i, x_j)$$.
- **RBF kernel:** $$k_{\text{RBF}}(x, x') = \sigma_f^2 \exp\!\left(-\frac{(x - x')^2}{2\ell^2}\right)$$.
- **Closed-form posterior:** Given noisy observations $$y = f(X) + \epsilon,\ \epsilon \sim \mathcal{N}(0, \sigma_n^2 I)$$:
  $$\boldsymbol{\mu}_* = K_* (K + \sigma_n^2 I)^{-1} \mathbf{y}, \qquad \mathbf{\Sigma}_* = K_{**} - K_* (K + \sigma_n^2 I)^{-1} K_*^T.$$

![Gaussian Process Posterior with 95% Credible Band]({{ site.baseurl }}/img/chapter_img/chapter10/gaussian_process_posterior.png)

*Figure 10.1. GP regression with an RBF kernel: uncertainty collapses near data points and expands smoothly across unobserved gaps.*

## 1. Worked Example: Predicting One New Point

With $$m(x)=0$$, RBF kernel ($$\sigma_f=1, \ell=1$$), zero noise, and one datum $$(x_1=0, y_1=2.0)$$, predict at $$x_*=1$$:
- $$K = [1]$$, $$K_* = [e^{-0.5}] \approx [0.6065]$$, $$K_{**} = [1]$$.
- Posterior mean: $$\mu_* = 0.6065 \times 2.0 \approx 1.213$$; posterior variance: $$\Sigma_* = 1 - 0.6065^2 \approx 0.632$$.

### Interactive Lab: Explore GP Kernels & Posterior Uncertainty

<div style="margin:1.5rem 0;">
<iframe src="{{ site.baseurl }}/public/interactive/gp_kernel_lab.html" style="width:100%;height:560px;border:1px solid #ddd;border-radius:10px;background:#fff;" loading="lazy" title="Gaussian Process Kernel Lab"></iframe>
</div>

---

## Exercises

1. **Two-point hand calculation:** With the same RBF kernel ($$\sigma_f=1, \ell=1, \sigma_n=0$$), compute $$\mu_*$$ and $$\Sigma_*$$ at $$x_* = 0.5$$ given observations $$(0, 1)$$ and $$(1, 1)$$.
2. **Computational scaling:** Why does exact GP inference cost $$O(n^3)$$, and how do inducing points or Hilbert-space GP (HSGP) approximations help?
3. **PyMC practice:** Fit a noisy nonlinear curve with `pm.gp.Marginal` and `pm.gp.cov.Matern52`, then plot 10 posterior function draws.
