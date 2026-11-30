---
layout: post
title: "Lesson 10.4: Variational Inference, ELBO & ADVI"
chapter: '10'
order: 4
owner: Nguyen Le Linh
lang: en
categories:
- chapter10
lesson_type: required
---

MCMC is the gold standard for asymptotic accuracy, yet on models with 100,000 parameters and millions of rows, NUTS can take days. **Variational Inference (VI)** turns **sampling** into **optimization**: pick a tractable family $$q_\phi(\theta)$$ and use gradient ascent to pull it as close as possible to the true posterior $$p(\theta \mid y)$$.

---

## Learning Objectives

- Measure distributional distance with **Kullback–Leibler (KL) Divergence**.
- Derive and interpret the **Evidence Lower Bound (ELBO)**.
- Understand **Mean-Field VI / ADVI** in PyMC, including its classic variance-underestimation behavior.

## Key Ideas: Maximizing the ELBO

By Bayes' theorem:
$$\log p(y) = \underbrace{\mathbb{E}_{q_\phi}\!\left[\log p(y \mid \theta)\right] - \operatorname{KL}\!\left(q_\phi(\theta) \parallel p(\theta)\right)}_{\text{ELBO}(\phi)} + \operatorname{KL}\!\left(q_\phi(\theta) \parallel p(\theta \mid y)\right).$$
Because $$\log p(y)$$ is constant in $$\phi$$ and $$\operatorname{KL} \ge 0$$, maximizing the **ELBO** minimizes $$\operatorname{KL}(q_\phi \parallel p(\theta \mid y))$$ without ever computing $$p(y)$$.

![Mean-Field VI Underestimates Variance]({{ site.baseurl }}/img/chapter_img/chapter10/variational_inference_kl.png)

*Figure 10.4. Mean-field VI (dashed red) fits an axis-aligned Gaussian inside a correlated posterior (solid blue), underestimating marginal variance.*

## 1. Running ADVI in PyMC

```python
import pymc as pm

with model:
    approx = pm.fit(n=20_000, method="advi", random_seed=42)
    idata_vi = approx.sample(draws=2000)
```

---

## Exercises

1. **Derive the ELBO:** Prove in 4 lines that $$\log p(y) - \operatorname{KL}(q \parallel p(\cdot \mid y)) = \mathbb{E}_q[\log p(y, \theta) - \log q(\theta)]$$.
2. **Zero-forcing property:** Explain why minimizing reverse KL penalizes placing mass where $$p(\theta \mid y) \approx 0$$.
3. **ADVI vs. NUTS benchmark:** Compare runtime and 95% HDI width between `pm.sample()` and `pm.fit(method="advi")` on a logistic regression model.
