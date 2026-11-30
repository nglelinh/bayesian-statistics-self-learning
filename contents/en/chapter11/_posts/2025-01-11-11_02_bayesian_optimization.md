---
layout: post
title: "Lesson 11.2: Bayesian Optimization & Acquisition Functions"
chapter: '11'
order: 2
owner: Nguyen Le Linh
lang: en
categories:
- chapter11
lesson_type: required
---

When tuning deep-learning hyperparameters or designing physical experiments where **each evaluation costs hours of compute or thousands of dollars** and gradients do not exist, grid search is hopeless. **Bayesian Optimization** pairs a **GP surrogate model** with an **acquisition function** to pick the most informative next query at every step.

---

## Learning Objectives

- Understand the two-part Bayesian Optimization loop: **GP Surrogate** + **Acquisition Function**.
- Compare **Upper Confidence Bound (UCB)** and **Expected Improvement (EI)**.
- Explain how acquisition functions trade off high predicted mean (exploitation) against high uncertainty (exploration).

## Key Ideas: UCB & Expected Improvement

- **UCB:** $$\operatorname{UCB}(x) = \mu_t(x) + \kappa\,\sigma_t(x)$$.
- **EI:** $$\operatorname{EI}(x) = (\mu_t(x) - f^+)\Phi(Z) + \sigma_t(x)\phi(Z),\quad Z = \frac{\mu_t(x) - f^+}{\sigma_t(x)}$$.
- **Next query:** $$x_{t+1} = \arg\max_x \alpha_t(x)$$.

![Bayesian Optimization with GP Surrogate and UCB]({{ site.baseurl }}/img/chapter_img/chapter11/bayesian_optimization_ucb.png)

*Figure 11.2. Top: unknown objective, GP surrogate, and evaluated points. Bottom: UCB acquisition selecting the optimal next query $$x^*$$.*

---

## Exercises

1. **Hand comparison:** With $$f^+ = 1.2$$, compare point $$A\ (\mu=1.15, \sigma=0.05)$$ and point $$B\ (\mu=1.00, \sigma=0.30)$$ under UCB with $$\kappa = 2$$.
2. **When NOT to use BO:** Identify two problem regimes where standard GP-based Bayesian Optimization is outperformed by gradient descent or random search.
3. **1D BO script:** Maximize $$f(x) = \sin(1.2x) + 0.4\cos(2.5x)$$ on $$[0, 6]$$ in Python and report iterations to reach error $$< 0.02$$.
