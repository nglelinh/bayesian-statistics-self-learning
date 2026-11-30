---
layout: post
title: "Lesson 11.1: Bayesian A/B Testing & Thompson Sampling"
chapter: '11'
order: 1
owner: Nguyen Le Linh
lang: en
categories:
- chapter11
lesson_type: required
---

Traditional frequentist A/B testing locks you into fixed sample sizes, forbids peeking mid-experiment, and wastes half your traffic on an inferior variant for weeks. **Bayesian A/B Testing** and **Thompson Sampling** remove both limitations—reporting direct win probabilities and expected loss while dynamically routing traffic toward winning variants in real time.

---

### Short Video: Thompson Sampling on a Multi-Armed Bandit

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/thompson-sampling-bandit.mp4"></video>
</div>

Live bandit animation of 3 competing Beta posteriors: each round samples $$\tilde{\theta}_k$$ from every curve, pulls the winning arm, observes reward/loss, and sharpens the winning posterior in real time (Vietnamese narration).

---

## Learning Objectives

- Compute **Probability of Being Best** $$P(\theta_B > \theta_A \mid D)$$ and **Expected Loss** in Bayesian A/B tests.
- Understand how **Thompson Sampling** naturally balances exploration and exploitation.
- Implement a Beta–Bernoulli Thompson Sampling bandit loop.

## Key Ideas: Expected Loss & Thompson Sampling

- **Beta–Binomial updating:** $$\theta_k \mid D \sim \operatorname{Beta}(\alpha_0 + s_k,\ \beta_0 + f_k)$$.
- **Expected Loss of choosing B:** $$\mathbb{E}[\max(\theta_A - \theta_B, 0) \mid D]$$. Stop as soon as expected loss drops below your business threshold $$\epsilon$$.
- **Thompson Sampling loop:** Sample $$\tilde{\theta}_k \sim \operatorname{Beta}(\alpha_k, \beta_k)$$ for each arm, pull $$k^* = \arg\max_k \tilde{\theta}_k$$, observe $$r \in \{0, 1\}$$, and update $$\alpha_{k^*} \mathrel{+}= r,\ \beta_{k^*} \mathrel{+}= 1-r$$.

![Thompson Sampling Posteriors over 3 Variants]({{ site.baseurl }}/img/chapter_img/chapter11/thompson_sampling_ab.png)

*Figure 11.1. Posterior Beta curves for three variants: Thompson Sampling automatically routes most traffic to Variant B.*

### Interactive Lab: Multi-Armed Bandit Simulator

<div style="margin:1.5rem 0;">
<iframe src="{{ site.baseurl }}/public/interactive/thompson_bandit_lab.html" style="width:100%;height:560px;border:1px solid #ddd;border-radius:10px;background:#fff;" loading="lazy" title="Thompson Sampling Bandit Lab"></iframe>
</div>

---

## Exercises

1. **Win probability & loss:** Compute $$P(\theta_B > \theta_A \mid D)$$ and $$\text{Expected Loss}(B)$$ for $$\operatorname{Beta}(12, 88)$$ vs. $$\operatorname{Beta}(18, 82)$$ using 50,000 NumPy draws.
2. **Self-annealing exploration:** Explain why Thompson Sampling explores less as sample size $$n_k$$ grows.
3. **Regret comparison:** Simulate 1,000 rounds for true rates $$(0.10, 0.18, 0.07)$$ and plot cumulative regret for 50/50 A/B testing vs. Thompson Sampling.
