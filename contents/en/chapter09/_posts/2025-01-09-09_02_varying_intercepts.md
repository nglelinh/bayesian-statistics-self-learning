---
layout: post
title: "Lesson 9.2: Varying Intercepts Models"
chapter: '09'
order: 2
owner: Nguyen Le Linh
lang: en
categories:
- chapter09
lesson_type: required
---

When studying how study hours $$x$$ affect test scores $$y$$ across 30 classrooms, each classroom has its own baseline $$\alpha_j$$ while sharing a similar learning slope $$\beta$$. **Varying-intercepts models** give every group its own parallel regression line while partially pooling all baselines through a shared population distribution.

---

## Learning Objectives

- Specify a generative varying-intercepts Bayesian linear regression model.
- Decompose variance into between-group ($$\sigma_\alpha^2$$) and within-group ($$\sigma^2$$) components using the **Intraclass Correlation Coefficient (ICC)**.
- Implement and interpret varying intercepts in PyMC.

## Key Ideas: Variance Decomposition & ICC

- **Generative model:**
  $$y_i \sim \mathcal{N}(\mu_i, \sigma^2), \qquad \mu_i = \alpha_{g[i]} + \beta x_i, \qquad \alpha_j \sim \mathcal{N}(\mu_\alpha, \sigma_\alpha^2).$$
- **ICC:** $$\text{ICC} = \frac{\sigma_\alpha^2}{\sigma_\alpha^2 + \sigma^2}$$ measures the fraction of total outcome variance explained by group membership.

![Varying Intercepts Model]({{ site.baseurl }}/img/chapter_img/chapter09/varying_intercepts.png)

*Figure 9.2. Parallel group regression lines sharing slope $$\beta = 1.6$$ with group-specific baselines $$\alpha_j$$.*

## 1. PyMC Implementation

```python
import pymc as pm

with pm.Model() as varying_intercept_model:
    mu_a = pm.Normal("mu_a", mu=0, sigma=10)
    sigma_a = pm.HalfNormal("sigma_a", sigma=5)
    alpha = pm.Normal("alpha", mu=mu_a, sigma=sigma_a, shape=n_groups)
    beta = pm.Normal("beta", mu=0, sigma=5)
    sigma = pm.HalfNormal("sigma", sigma=5)

    mu = alpha[group_idx] + beta * x_data
    y_obs = pm.Normal("y_obs", mu=mu, sigma=sigma, observed=y_data)
    idata = pm.sample(2000, tune=1000, target_accept=0.9, random_seed=42)
```

---

## Exercises

1. **Compute ICC:** Given posterior estimates $$\sigma_\alpha = 1.5$$ and $$\sigma = 2.0$$, compute the ICC and interpret it.
2. **Predicting an unseen group:** How do you draw posterior predictive values for a brand-new classroom #31 with zero observations?
3. **Comparison with dummy variables:** Explain why varying intercepts outperform unregularized one-hot group indicators out of sample.
