---
layout: post
title: "Lesson 9.3: Varying Slopes & LKJ Correlation Priors"
chapter: '09'
order: 3
owner: Nguyen Le Linh
lang: en
categories:
- chapter09
lesson_type: required
---

In McElreath's classic café waiting-time example, cafés that are busiest in the morning (high intercept $$\alpha_j$$) also experience the sharpest afternoon drop in wait time (steeper negative slope $$\beta_j$$). Not only do intercepts and slopes vary across groups—they **covary**.

---

## Learning Objectives

- Extend hierarchical regression to **Varying Intercepts and Slopes** via a multivariate normal population prior.
- Understand covariance decomposition $$\mathbf{\Sigma} = \operatorname{diag}(\boldsymbol{\sigma})\,\mathbf{R}\,\operatorname{diag}(\boldsymbol{\sigma})$$ and the **LKJ($$\eta$$)** correlation prior.
- Implement correlated varying effects in PyMC with `pm.LKJCholeskyCov`.

## Key Ideas: Covariance & LKJ Priors

- **Bivariate group prior:** $$\begin{pmatrix} \alpha_j \\ \beta_j \end{pmatrix} \sim \mathcal{N}\!\left(\begin{pmatrix} \mu_\alpha \\ \mu_\beta \end{pmatrix}, \mathbf{\Sigma}\right)$$.
- **LKJ($$\eta$$) prior on correlation $$\mathbf{R}$$:** In 2D, $$p(\rho) \propto (1 - \rho^2)^{\eta - 1}$$. $$\eta = 1$$ is flat on $$[-1, 1]$$; $$\eta = 2$$ gently regularizes away from $$\pm 1$$; larger $$\eta$$ shrinks toward the identity matrix.

![LKJ Priors and Correlated Varying Slopes]({{ site.baseurl }}/img/chapter_img/chapter09/varying_slopes_lkj.png)

*Figure 9.3. Left: LKJ densities for $$\eta \in \{1, 2, 4\}$$. Right: negatively correlated group intercepts and slopes.*

## 1. PyMC Implementation

```python
import pymc as pm

with pm.Model() as varying_slopes_model:
    chol, corr, stds = pm.LKJCholeskyCov(
        "chol", n=2, eta=2.0, sd_dist=pm.Exponential.dist(1.0), compute_corr=True
    )
    mu_ab = pm.Normal("mu_ab", mu=[5.0, 1.0], sigma=[3.0, 1.0], shape=2)
    ab = pm.MvNormal("ab", mu=mu_ab, chol=chol, shape=(n_groups, 2))

    mu = ab[group_idx, 0] + ab[group_idx, 1] * x_data
    sigma = pm.Exponential("sigma", 1.0)
    y_obs = pm.Normal("y_obs", mu=mu, sigma=sigma, observed=y_data)
```

---

## Exercises

1. **LKJ density ratio:** For $$\eta = 2$$ in 2D, compute the density ratio between $$\rho = 0$$ and $$\rho = 0.8$$.
2. **Borrowing strength across parameters:** Give a real-world example where modeling $$\operatorname{Corr}(\alpha_j, \beta_j)$$ improves small-group estimates.
3. **Posterior check:** Write an ArviZ snippet to extract the 95% HDI of `corr[0, 1]` from the PyMC model above.
