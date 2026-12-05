---
layout: post
title: "Bài 10.2: Mô hình Hỗn hợp Bayes (Bayesian Mixture Models) & Nhãn ẩn"
chapter: '10'
order: 2
owner: Nguyen Le Linh
lang: vi
categories:
- chapter10
lesson_type: required
---

Dữ liệu chiều cao của một quần thể hỗn hợp hay thời gian phản hồi của một hệ thống máy chủ thường có **hai hoặc nhiều đỉnh** — không một phân phối chuẩn đơn lẻ nào khớp nổi. **Mô hình hỗn hợp Bayes (Bayesian Mixture Models)** mô tả dữ liệu như sự pha trộn của $$K$$ phân phối thành phần, trong đó mỗi điểm dữ liệu $$y_i$$ mang một **biến ẩn (latent variable)** $$z_i \in \{1, \dots, K\}$$ cho biết nó sinh ra từ cụm nào.

---
### Video ngắn: Mô hình Hỗn hợp & Xác suất thuộc cụm

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/mixture-model-responsibilities.mp4"></video>
</div>

Video dài khoảng 29 giây (có thuyết minh tiếng Việt): trượt điểm quan sát y dọc hỗn hợp 2 phân phối chuẩn để xem 2 thanh xác suất hậu nghiệm P(Cụm 1 &#124; y) và P(Cụm 2 &#124; y) đổi nhịp trực tiếp.

---


## Mục tiêu học tập

- Viết mô hình sinh dữ liệu của Gaussian Mixture Model (GMM) với prior Dirichlet cho trọng số cụm $$\boldsymbol{\pi}$$.
- Tính xác suất hậu nghiệm thuộc cụm (responsibility) $$P(z_i = k \mid y_i, \boldsymbol{\theta})$$ bằng định lý Bayes.
- Nhận diện và khắc phục hiện tượng **Hoán vị nhãn (Label Switching)** khi chạy MCMC trên mô hình hỗn hợp.

## Kiến thức cần nhớ: Phép biên hóa biến ẩn và Prior Dirichlet

- **Phân phối hỗn hợp (Marginalized Likelihood):**
  $$p(y_i \mid \boldsymbol{\pi}, \boldsymbol{\mu}, \boldsymbol{\sigma}) = \sum_{k=1}^{K} \pi_k\,\mathcal{N}(y_i \mid \mu_k, \sigma_k^2), \qquad \sum_{k=1}^K \pi_k = 1,\ \boldsymbol{\pi} \sim \operatorname{Dirichlet}(\boldsymbol{\alpha}).$$
- **Khử biến rời rạc cho HMC/NUTS:** HMC không lấy đạo hàm qua biến rời rạc $$z_i$$ được, nên trong PyMC ta luôn dùng `pm.NormalMixture` (cộng biên theo $$k = 1 \dots K$$) rồi tính lại xác suất thuộc cụm sau khi lấy mẫu!
- **Bẫy Label Switching:** Đổi tên Cụm 1 thành Cụm 2 cho cùng giá trị likelihood! Cách khắc phục chuẩn trong PyMC là áp ràng buộc thứ tự `transform=pm.distributions.transforms.ordered` lên vector trung bình $$\mu_1 < \mu_2 < \dots < \mu_K$$.

![Mô hình hỗn hợp hai phân phối chuẩn]({{ site.baseurl }}/img/chapter_img/chapter10/mixture_model.png)

*Hình 10.2. Phân phối hỗn hợp gồm 40% thành phần $$\mathcal{N}(0.5, 1.0^2)$$ và 60% thành phần $$\mathcal{N}(5.0, 1.3^2)$$.*

## 1. Ví dụ cầm tay chỉ việc: Tính xác suất thuộc cụm

Với hỗn hợp ở Hình 10.2 ($$\pi_1 = 0.4, \mathcal{N}(0.5, 1^2)$$ và $$\pi_2 = 0.6, \mathcal{N}(5.0, 1.3^2)$$), xét một điểm quan sát $$y = 2.5$$:
- Thành phần 1: $$\pi_1 \mathcal{N}(2.5 \mid 0.5, 1^2) \approx 0.4 \times 0.0540 = 0.0216$$.
- Thành phần 2: $$\pi_2 \mathcal{N}(2.5 \mid 5.0, 1.3^2) \approx 0.6 \times 0.0484 = 0.0290$$.
- Xác suất hậu nghiệm thuộc cụm 2: $$P(z = 2 \mid y = 2.5) = \frac{0.0290}{0.0216 + 0.0290} \approx 57.3\%$$. Thay vì gán cứng 0/1 như K-means, mô hình Bayes báo trung thực độ mơ hồ 42.7% vs. 57.3%!

```python
import pymc as pm

with pm.Model() as gmm:
    w = pm.Dirichlet("w", a=[2.0, 2.0])
    mu = pm.Normal("mu", mu=[0.0, 5.0], sigma=2.0, shape=2,
                   transform=pm.distributions.transforms.ordered)
    sigma = pm.HalfNormal("sigma", sigma=2.0, shape=2)
    y_obs = pm.NormalMixture("y_obs", w=w, mu=mu, sigma=sigma, observed=y_data)
    idata = pm.sample(2000, tune=1000, random_seed=42)
```

---

## Bài tập thực hành

1. **Tính tay responsibility:** Dùng cùng mô hình Hình 10.2, tính $$P(z = 1 \mid y = 1.0)$$ và $$P(z = 1 \mid y = 4.0)$$.
2. **Prior hỗn hợp liên hợp (Wiley):** Nếu prior cho $$\theta$$ là hỗn hợp $$0.9\,\operatorname{Beta}(10, 10) + 0.1\,\operatorname{Beta}(1, 1)$$, chứng minh hậu nghiệm sau khi quan sát $$k$$ lần ngửa trên $$n$$ lần tung vẫn là hỗn hợp hai phân phối Beta và giải thích vì sao prior này "chống sốc" tốt khi dữ liệu mâu thuẫn với niềm tin ban đầu.
3. **Chọn số cụm $$K$$:** So sánh mô hình $$K = 2$$ và $$K = 3$$ trên dữ liệu mô phỏng bằng PSIS-LOO trong ArviZ.
