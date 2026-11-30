---
layout: post
title: "Bài 10.4: Suy luận Biến phân (Variational Inference), ELBO & ADVI"
chapter: '10'
order: 4
owner: Nguyen Le Linh
lang: vi
categories:
- chapter10
lesson_type: required
---

MCMC là tiêu chuẩn vàng về độ chính xác tiệm cận, nhưng khi mô hình có 100.000 tham số trên hàng triệu quan sát (như mô hình chủ đề văn bản hay mạng nơ-ron Bayes), chạy NUTS có thể mất nhiều ngày. **Suy luận Biến phân (Variational Inference — VI)** biến bài toán **lấy mẫu** thành bài toán **tối ưu hóa**: chọn một họ phân phối đơn giản $$q_\phi(\theta)$$ rồi dùng gradient ascent kéo nó lại gần hậu nghiệm thực $$p(\theta \mid y)$$ nhất có thể.

---
### Video ngắn: Suy luận Biến phân (VI): Cực đại ELBO & Co hẹp phương sai

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/variational-inference-elbo.mp4"></video>
</div>

Video dài khoảng 30 giây (có thuyết minh tiếng Việt): elip Mean-Field VI dịch chuyển theo gradient ascent tăng ELBO, hạ KL và cho thấy lý do Reverse KL đánh giá thấp phương sai ở hai đuôi.

---


## Mục tiêu học tập

- Hiểu cách đo khoảng cách giữa $$q_\phi(\theta)$$ và $$p(\theta \mid y)$$ bằng **phân kỳ Kullback–Leibler (KL Divergence)**.
- Chứng minh và diễn giải **Cận dưới Bằng chứng (ELBO — Evidence Lower Bound)** như sự cân bằng giữa độ khớp dữ liệu và lực kéo về prior.
- Hiểu ưu/nhược điểm của **Mean-Field VI / ADVI** trong PyMC, đặc biệt là xu hướng đánh giá thấp phương sai hậu nghiệm.

## Kiến thức cần nhớ: Từ KL Divergence đến ELBO

Ta muốn cực tiểu hóa $$\operatorname{KL}\!\left(q_\phi(\theta) \parallel p(\theta \mid y)\right) = \mathbb{E}_q\!\left[\log \frac{q_\phi(\theta)}{p(\theta \mid y)}\right]$$. Biến đổi bằng quy tắc Bayes $$p(\theta \mid y) = \frac{p(y, \theta)}{p(y)}$$, ta thu được đẳng thức nền tảng của VI:

$$\log p(y) = \underbrace{\mathbb{E}_{q_\phi}\!\left[\log p(y \mid \theta)\right] - \operatorname{KL}\!\left(q_\phi(\theta) \parallel p(\theta)\right)}_{\text{ELBO}(\phi)} + \operatorname{KL}\!\left(q_\phi(\theta) \parallel p(\theta \mid y)\right).$$

Vì $$\log p(y)$$ không phụ thuộc vào $$\phi$$ và $$\operatorname{KL} \ge 0$$, việc **cực đại hóa $$\text{ELBO}(\phi)$$ tương đương tuyệt đối với cực tiểu hóa $$\operatorname{KL}(q_\phi \parallel p(\theta \mid y))$$** — mà hoàn toàn không cần biết $$p(y)$$!

![Mean-Field VI đánh giá thấp phương sai của hậu nghiệm tương quan]({{ site.baseurl }}/img/chapter_img/chapter10/variational_inference_kl.png)

*Hình 10.4. Khi hậu nghiệm thực tương quan chéo (đường liền xanh), xấp xỉ Mean-Field độc lập $$q(\theta_1, \theta_2) = q_1(\theta_1)q_2(\theta_2)$$ (đường đứt đỏ) co lại vào vùng lõi để tránh bị phạt nặng ở nơi $$p \approx 0$$ — dẫn tới đánh giá thấp phương sai.*

## 1. Chạy ADVI chỉ với một dòng trong PyMC

**ADVI (Automatic Differentiation Variational Inference)** tự động biến đổi mọi tham số bị chặn về $$\mathbb{R}^d$$ rồi tối ưu ELBO bằng gradient ngẫu nhiên:

```python
import pymc as pm

with model:
    approx = pm.fit(n=20_000, method="advi", random_seed=42)
    idata_vi = approx.sample(draws=2000)
```

| Tiêu chí | MCMC (NUTS) | Variational Inference (ADVI) |
|---|---|---|
| Bản chất | Lấy mẫu chuỗi Markov | Tối ưu hóa hàm ELBO |
| Độ chính xác tiệm cận | Hội tụ đúng hậu nghiệm thực | Có sai số xấp xỉ (thường đánh giá thấp phương sai) |
| Tốc độ trên dữ liệu lớn | Chậm | Rất nhanh (hỗ trợ mini-batch) |

---

## Bài tập thực hành

1. **Chứng minh đẳng thức ELBO:** Tự viết lại 4 dòng biến đổi đại số chứng minh $$\log p(y) - \operatorname{KL}(q \parallel p(\cdot \mid y)) = \mathbb{E}_q[\log p(y, \theta) - \log q(\theta)]$$.
2. **Tại sao Reverse KL lại "né đuôi" (zero-forcing)?** Dựa vào biểu thức $$\int q(\theta)\log\frac{q(\theta)}{p(\theta \mid y)}\,d\theta$$, giải thích chuyện gì xảy ra nếu $$q(\theta) > 0$$ tại vùng mà $$p(\theta \mid y) \approx 0$$.
3. **So sánh ADVI vs. NUTS:** Chạy cùng một mô hình hồi quy logistic trong PyMC bằng `pm.sample()` và `pm.fit(method="advi")`; so sánh thời gian chạy và độ rộng 95% HDI của các hệ số.
