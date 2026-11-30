---
layout: post
title: "Lesson 3.4: Hamiltonian Monte Carlo (HMC/NUTS) & Convergence Diagnostics"
chapter: '03'
order: 4
owner: Nguyen Le Linh
lang: en
categories:
- chapter03
lesson_type: required
---

In 100 dimensions, blind random-walk proposals almost always land outside the posterior's high-probability **typical set**, trapping Metropolis chains. Modern probabilistic programming engines—**PyMC**, **Stan**, and **NumPyro**—solve this by borrowing classical physics: **Hamiltonian Monte Carlo (HMC)** and its self-tuning extension, the **No-U-Turn Sampler (NUTS)**.

---

### Short Video: HMC Physics vs. Random-Walk Metropolis

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/mcmc-metropolis-hmc.mp4"></video>
</div>

Physics-driven animation comparing random-walk Metropolis rejections against a frictionless HMC particle gliding across the potential energy bowl $$U(\theta) = -\log p(\theta \mid y)$$ via symplectic leapfrog integration (Vietnamese narration).

---

## Learning Objectives

- Understand HMC's physical analogy: potential energy $$U(\theta) = -\log \tilde{p}(\theta)$$, random momentum $$p$$, and Hamiltonian trajectories.
- Understand **Leapfrog integration** and **NUTS** automatic trajectory termination.
- Diagnose MCMC health using **Trace plots**, **$$\hat{R}$$ (Gelman–Rubin)**, **ESS**, and **Divergent transitions**.

## Key Ideas: Physics Replaces Random Walks

- **Hamiltonian energy:** Combine potential energy $$U(\theta) = -\log \tilde{p}(\theta)$$ with kinetic energy $$K(p) = \frac{1}{2} p^T M^{-1} p$$ to get $$H(\theta, p) = U(\theta) + K(p)$$.
- **Hamilton's equations:**
  $$\frac{d\theta}{dt} = M^{-1} p, \qquad \frac{dp}{dt} = \nabla_\theta \log \tilde{p}(\theta).$$
  Using the **gradient** lets HMC glide far across the typical set in a single transition with high acceptance.
- **Leapfrog & NUTS:** Leapfrog updates momentum by half a step, position by a full step, and momentum by half a step to conserve energy accurately. **NUTS** automatically stops simulating as soon as the trajectory begins making a U-turn.

## 1. The Four Essential MCMC Diagnostics

![Healthy vs Non-Converged MCMC Chains]({{ site.baseurl }}/img/chapter_img/chapter03/mcmc_diagnostics.png)

*Figure 3.4. Left: well-mixed chains ($$\hat{R} \approx 1.00$$, high ESS). Right: drifting chains ($$\hat{R} > 1.2$$) that must not be trusted.*

1. **Trace / Rank plots:** Multiple independently initialized chains should overlap like a "fuzzy caterpillar."
2. **$$\hat{R}$$ (Gelman–Rubin):** Compares between-chain to within-chain variance. Modern threshold: **$$\hat{R} < 1.01$$**.
3. **Effective Sample Size (ESS):** Accounts for autocorrelation $$\rho_k$$:
   $$\text{ESS} = \frac{N}{1 + 2\sum_{k=1}^{\infty} \rho_k}.$$
   Aim for $$\text{ESS}_{\text{bulk}} > 400$$ and $$\text{ESS}_{\text{tail}} > 400$$ (higher for precise tail/HDI bounds).
4. **Divergent transitions:** When posterior curvature spikes sharply (such as Neal's funnel in Chapter 9), Leapfrog energy conservation breaks down, flagging a **divergence**—a priceless geometric warning.

### Worked Example: Running Diagnostics in PyMC & ArviZ

```python
import pymc as pm
import arviz as az

with pm.Model() as model:
    theta = pm.Beta("theta", alpha=2, beta=2)
    y_obs = pm.Binomial("y_obs", n=9, p=theta, observed=6)
    idata = pm.sample(draws=2000, tune=1000, chains=4, target_accept=0.9, random_seed=42)

summary = az.summary(idata, var_names=["theta"], hdi_prob=0.95)
print(summary[["mean", "sd", "hdi_2.5%", "hdi_97.5%", "ess_bulk", "ess_tail", "r_hat"]])
print("Divergences:", int(idata.sample_stats["diverging"].sum()))
```

---

## Exercises

1. **1D Leapfrog lab:** Simulate 100 Leapfrog steps on $$U(\theta) = \frac{1}{2}\theta^2$$ from $$(\theta_0, p_0) = (0, 1)$$ with $$\epsilon = 0.2$$ vs. $$\epsilon = 1.9$$ and plot total energy $$H(t)$$.
2. **Analytical ESS:** Compute ESS for $$N = 4000$$ draws with geometric autocorrelation $$\rho_k = 0.8^k$$.
3. **Diagnostic sensitivity:** Compare `r_hat`, `ess_bulk`, and 95% HDI stability in the PyMC snippet above between `draws=50` and `draws=2000`.
