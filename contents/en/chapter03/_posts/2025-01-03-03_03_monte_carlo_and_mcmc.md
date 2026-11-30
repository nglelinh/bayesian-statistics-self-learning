---
layout: post
title: "Lesson 3.3: Monte Carlo, Metropolis–Hastings & Gibbs Sampling"
chapter: '03'
order: 3
owner: Nguyen Le Linh
lang: en
categories:
- chapter03
lesson_type: required
---

In a 20-parameter Bayesian model, grid approximation requires more points than atoms in the observable universe, while Laplace approximation fails on skewed or funnel-shaped posteriors. How can we draw exact asymptotic samples from $$p(\theta \mid y) = \frac{p(y \mid \theta) p(\theta)}{p(y)}$$ without ever computing the normalizing integral $$p(y)$$? The breakthrough answer is **Markov Chain Monte Carlo (MCMC)**.

---

## Learning Objectives

- Understand why posterior ratios $$\frac{p(\theta^* \mid y)}{p(\theta^{(t)} \mid y)}$$ cancel the intractable normalizing constant $$p(y)$$.
- Implement and trace the **Metropolis–Hastings** proposal–acceptance algorithm.
- Understand **Gibbs Sampling** as a special case of Metropolis–Hastings with 100% acceptance via full conditional distributions.

## Key Ideas: Markov Chains & Detailed Balance

- **Stationary target:** MCMC constructs a Markov chain $$\theta^{(0)}, \theta^{(1)}, \dots$$ whose long-run stationary distribution equals the target posterior $$\pi(\theta) = p(\theta \mid y)$$.
- **Detailed balance:** If transitions satisfy $$\pi(\theta) T(\theta \to \theta') = \pi(\theta') T(\theta' \to \theta)$$, then $$\pi$$ is guaranteed to be stationary.
- **No normalizing constant needed:** Acceptance ratios depend only on $$\tilde{p}(\theta) = p(y \mid \theta) p(\theta)$$, bypassing $$p(y)$$ completely.

## 1. The Metropolis–Hastings Algorithm

From current state $$\theta^{(t)}$$:
1. **Propose** $$\theta^* \sim q(\theta^* \mid \theta^{(t)})$$.
2. **Compute acceptance probability:**
   $$\alpha(\theta^{(t)}, \theta^*) = \min\!\left(1,\ \frac{\tilde{p}(\theta^*)\, q(\theta^{(t)} \mid \theta^*)}{\tilde{p}(\theta^{(t)})\, q(\theta^* \mid \theta^{(t)})}\right).$$
   For symmetric proposals ($$q(\theta^{(t)} \mid \theta^*) = q(\theta^* \mid \theta^{(t)})$$), this simplifies to the classic **Metropolis** ratio $$\min(1, \tilde{p}(\theta^*)/\tilde{p}(\theta^{(t)}))$$.
3. **Accept or stay:** Draw $$u \sim \operatorname{Uniform}(0, 1)$$; if $$u < \alpha$$ set $$\theta^{(t+1)} = \theta^*$$, else stay at $$\theta^{(t)}$$.

### Worked Example: 3 Steps on $$\operatorname{Beta}(7, 4)$$

With unnormalized density $$\tilde{p}(\theta) = \theta^6 (1-\theta)^3$$ starting at $$\theta^{(0)} = 0.40$$ ($$\tilde{p} \approx 8.85 \times 10^{-4}$$):
- **Step 1:** Propose $$\theta^* = 0.60$$ ($$\tilde{p} \approx 2.99 \times 10^{-3}$$). Ratio $$r \approx 3.37 > 1 \implies$$ accept, $$\theta^{(1)} = 0.60$$.
- **Step 2:** Propose $$\theta^* = 0.85$$ ($$\tilde{p} \approx 1.27 \times 10^{-3}$$). Ratio $$r \approx 0.425$$. With $$u = 0.62 > 0.425 \implies$$ reject, $$\theta^{(2)} = 0.60$$.
- **Step 3:** Propose $$\theta^* = 0.70$$ ($$\tilde{p} \approx 3.18 \times 10^{-3}$$). Ratio $$r \approx 1.06 > 1 \implies$$ accept, $$\theta^{(3)} = 0.70$$.

![Metropolis-Hastings trace and histogram for Beta(7,4)]({{ site.baseurl }}/img/chapter_img/chapter03/mh_trace_hist.png)

*Figure 3.3. Metropolis trace (left) and post-burn-in histogram matching the exact $$\operatorname{Beta}(7, 4)$$ density (right).*

## 2. Gibbs Sampling

When full conditionals $$p(\theta_j \mid \theta_{-j}, y)$$ are known in closed form, **Gibbs sampling** cycles through each coordinate drawing directly from its conditional posterior. Because the proposal equals the exact conditional posterior, every move is accepted (acceptance rate = 100%). Yet under strong parameter correlation, both random-walk Metropolis and Gibbs zig-zag slowly—motivating HMC/NUTS in Lesson 3.4.

### Interactive: Compare Metropolis, Gibbs, and HMC

<div data-demo="mcmc-explainer" data-lang="en"></div>
<script src="{{ '/public/js/explainers/bayes-explainer.js' | relative_url }}"></script>

---

## Exercises

1. **Step-size tuning:** Run a 5,000-step Metropolis chain for $$\operatorname{Beta}(7, 4)$$ with $$\sigma_{\text{step}} \in \{0.01, 0.25, 2.0\}$$ and compare acceptance rates and trace mixing.
2. **Verify detailed balance:** Prove that $$\pi(x) q(y \mid x) \alpha(x, y) = \pi(y) q(x \mid y) \alpha(y, x)$$ for all $$x \neq y$$.
3. **Correlated Gibbs:** Implement a Gibbs sampler for a bivariate normal with $$\rho = 0.95$$ and measure its lag-1 autocorrelation.
