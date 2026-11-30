---
layout: post
title: "Lesson 11.4: Bayesian Deep Learning & Uncertainty Quantification"
chapter: '11'
order: 4
owner: Nguyen Le Linh
lang: en
categories:
- chapter11
lesson_type: required
---

A standard neural network trained on cats and dogs can still output **99.8% confidence for "cat"** when shown pure noise or an out-of-distribution image. **Bayesian Deep Learning (BDL)** brings posterior uncertainty to neural network weights so models know when to say **"I don't know."**

---

## Learning Objectives

- Distinguish **Aleatoric Uncertainty** (irreducible data noise) from **Epistemic Uncertainty** (model/data ignorance).
- Understand weight priors $$p(\mathbf{W})$$ and their link to L2 weight decay.
- Apply practical scalable approximations: **MC Dropout**, **Deep Ensembles**, and **Last-Layer Laplace**.

## Key Ideas: Two Uncertainties & Scalable Approximations

- **Predictive posterior:** $$p(y_* \mid x_*, D) \approx \frac{1}{M}\sum_{m=1}^M p(y_* \mid x_*, \mathbf{W}^{(m)})$$.
- **MC Dropout:** Keep dropout active at test time and average $$M$$ stochastic forward passes.
- **Deep Ensembles:** Train $$M = 5\text{–}10$$ independently initialized networks to capture multimodal weight posteriors.

![Aleatoric vs Epistemic Uncertainty in BDL]({{ site.baseurl }}/img/chapter_img/chapter11/bdl_uncertainty.png)

*Figure 11.4. Epistemic uncertainty surges inside the data gap $$[-0.6, 0.6]$$ and outside the training range.*

---

## Exercises

1. **Uncertainty taxonomy:** Give one concrete example of aleatoric uncertainty and one of epistemic uncertainty in medical imaging.
2. **Law of Total Variance:** Given $$M$$ MC Dropout passes outputting $$(\mu_m(x), \sigma_m^2(x))$$, write the decomposition into aleatoric and epistemic variance.
3. **MC Dropout demo:** Train a small dropout MLP on $$y = \sin(x) + \epsilon$$ over $$[-2, -0.5] \cup [0.5, 2]$$ and plot 50 stochastic predictions across $$[-3, 3]$$.
