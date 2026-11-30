---
layout: post
title: "Lesson 10.3: Bayesian Time Series, State-Space Models & Kalman Filter"
chapter: '10'
order: 3
owner: Nguyen Le Linh
lang: en
categories:
- chapter10
lesson_type: required
---

Whether guiding an Apollo spacecraft to the Moon or tracking an autonomous vehicle through noisy radar returns, engineers combine **physical motion predictions** with **noisy sensor measurements** millisecond by millisecond. That celebrated algorithm—the **Kalman Filter**—is literally **exact sequential Bayesian updating** for a linear Gaussian state-space model!

---

### Short Video: Physics Simulation of a Bayesian Kalman Filter

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/kalman-filter-tracking.mp4"></video>
</div>

Physics-driven animation of a moving body tracked under noisy radar readings: watch the prior uncertainty expand with process noise, snap tighter on each measurement update, and trace the filtered path with live Kalman Gain readouts (Vietnamese narration).

---

## Learning Objectives

- Formulate dynamic time series as **State-Space Models** (state transition + observation equations).
- Derive the 1D Kalman **Predict** and **Update** steps as conjugate Normal–Normal Bayesian updating.
- Interpret the **Kalman Gain $$K_t$$** as the precision-weighted balance between physics prediction and sensor data.

## Key Ideas: Predict–Update Cycle

- **State equation:** $$x_t = x_{t-1} + v\,\Delta t + w_t,\quad w_t \sim \mathcal{N}(0, Q)$$.
- **Observation equation:** $$y_t = x_t + \nu_t,\quad \nu_t \sim \mathcal{N}(0, R)$$.
- **Predict:** $$m_t^- = m_{t-1} + v\,\Delta t,\quad P_t^- = P_{t-1} + Q$$.
- **Update:** $$K_t = \frac{P_t^-}{P_t^- + R},\quad m_t = m_t^- + K_t(y_t - m_t^-),\quad P_t = (1 - K_t)P_t^-$$.

![1D Kalman Filter Tracking]({{ site.baseurl }}/img/chapter_img/chapter10/kalman_filter_tracking.png)

*Figure 10.3. True latent position (black), noisy radar measurements (red dots), and Kalman posterior mean with 95% credible band (blue).*

## 1. Worked Example: One Step by Hand

Start with $$m_0 = 10.0,\ P_0 = 4.0,\ v\Delta t = 2.0,\ Q = 1.0,\ R = 5.0$$, and observe $$y_1 = 15.0$$:
- **Predict:** $$m_1^- = 12.0,\ P_1^- = 5.0$$.
- **Gain:** $$K_1 = \frac{5.0}{5.0 + 5.0} = 0.50$$.
- **Update:** $$m_1 = 12.0 + 0.50(15.0 - 12.0) = 13.5,\quad P_1 = (1 - 0.50)\times 5.0 = 2.5$$.

### Interactive Lab: Real-Time Kalman Filter Simulator

<div style="margin:1.5rem 0;">
<iframe src="{{ site.baseurl }}/public/interactive/kalman_filter_lab.html" style="width:100%;height:560px;border:1px solid #ddd;border-radius:10px;background:#fff;" loading="lazy" title="Kalman Filter Interactive Lab"></iframe>
</div>

---

## Exercises

1. **Second step by hand:** Continuing from $$m_1 = 13.5, P_1 = 2.5$$, observe $$y_2 = 14.0$$ and compute $$m_2^-, P_2^-, K_2, m_2, P_2$$.
2. **Limiting regimes:** Analyze $$K_t$$ and $$m_t$$ as $$R \to 0$$ (perfect sensor) vs. $$R \to \infty$$ (useless sensor).
3. **Tunnel blackout:** How does the filter behave during 5 consecutive time steps with no sensor measurement $$y_t$$?
