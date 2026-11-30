---
layout: post
title: "Bài 9.4: Phễu Neal & Tái tham số hóa Centered vs. Non-Centered"
chapter: '09'
order: 4
owner: Nguyen Le Linh
lang: vi
categories:
- chapter09
lesson_type: required
---

Bạn viết một mô hình phân cấp cực kỳ gọn gàng bằng PyMC, bấm `pm.sample()`, và màn hình lập tức báo **87 divergences** kèm $$\hat{R} = 1.15$$. Dữ liệu không sai, công thức toán không sai — thủ phạm chính là **hình học "Phễu Neal" (Neal's Funnel)**, chiếc bẫy kinh điển nhất khi chạy HMC/NUTS trên mô hình đa tầng.

---
### Video ngắn: Thoát Phễu Neal bằng Tái tham số hóa Non-Centered

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/neals-funnel-reparam.mp4"></video>
</div>

Video dài khoảng 30 giây (có thuyết minh tiếng Việt): so sánh trực quan hạt HMC bị kẹt divergence đỏ ở đáy Phễu Neal (Centered) rồi biến hình sang đám mây tròn trơn tru (Non-Centered).

---


## Mục tiêu học tập

- Hiểu nguồn gốc hình học của **Phễu Neal (Neal's Funnel)** khi độ lệch chuẩn liên nhóm $$\tau$$ tiến gần 0.
- Biết cách chuyển đổi chính xác giữa **Centered Parameterization** và **Non-Centered Parameterization** mà không làm thay đổi mô hình toán học.
- Biết quy tắc thực hành: khi nào dùng Non-Centered (dữ liệu ít/nhiễu) và khi nào Centered lại tốt hơn (dữ liệu mỗi nhóm rất lớn).

## Kiến thức cần nhớ: Hai cách viết cùng một Mô hình

- **Centered Parameterization (Tham số hóa tâm hóa):**
  $$\theta_j \sim \mathcal{N}(\mu, \tau^2).$$
  Khi $$\tau$$ nhỏ, cổ phễu co hẹp theo hàm mũ; bước nhảy Leapfrog cố định $$\epsilon$$ của HMC bị bật văng khỏi thành phễu gây **divergences**.
- **Non-Centered Parameterization (Tham số hóa phi tâm hóa):** Tách biến ngẫu nhiên chuẩn tắc độc lập $$z_j \sim \mathcal{N}(0, 1)$$ rồi biến đổi tất định:
  $$\theta_j = \mu + \tau \cdot z_j.$$
  Về mặt xác suất, $$\theta_j$$ có **đúng cùng phân phối** $$\mathcal{N}(\mu, \tau^2)$$, nhưng không gian mà bộ lấy mẫu HMC phải duyệt nay là $$(z_j, \log \tau)$$ — hoàn toàn đẳng hướng và trơn tru!

![So sánh Phễu Neal Centered và hình học sạch Non-Centered]({{ site.baseurl }}/img/chapter_img/chapter09/neals_funnel.png)

*Hình 9.4. Trái: Centered parameterization tạo ra "cổ phễu" cực hẹp khi $$\log \tau < -2$$ khiến HMC sinh divergence. Phải: Non-centered parameterization biến không gian lấy mẫu thành đám mây tròn dễ duyệt.*

## 1. Ví dụ cầm tay chỉ việc: Bài toán 8 Schools trong PyMC

```python
import pymc as pm

# Dữ liệu 8 Schools kinh điển (Rubin 1981 / Gelman BDA3)
y = [28, 8, -3, 7, -1, 1, 18, 12]
sigma_y = [15, 10, 16, 11, 9, 11, 10, 18]

with pm.Model() as eight_schools_nc:
    mu = pm.Normal("mu", mu=0, sigma=5)
    tau = pm.HalfCauchy("tau", beta=5)
    # Non-centered parameterization: thoát hoàn toàn Neal's Funnel
    z = pm.Normal("z", mu=0, sigma=1, shape=8)
    theta = pm.Deterministic("theta", mu + tau * z)

    obs = pm.Normal("obs", mu=theta, sigma=sigma_y, observed=y)
    idata = pm.sample(2000, tune=1000, target_accept=0.95, random_seed=42)
```

## 2. Khi nào chọn Centered vs. Non-Centered?

| Tình huống dữ liệu | Hình học hậu nghiệm | Khuyến nghị |
|---|---|---|
| Dữ liệu mỗi nhóm ít, $$\tau$$ nhỏ hoặc bất định lớn | Cổ phễu sâu (prior chi phối) | **Non-Centered** |
| Dữ liệu mỗi nhóm rất lớn, likelihood sắc nét | Dữ liệu ghim chặt $$\theta_j$$, $$z_j = (\theta_j - \mu)/\tau$$ lại bị méo | **Centered** |

---

## Bài tập thực hành

1. **Tái hiện lỗi và sửa lỗi:** Chạy bài toán 8 Schools ở trên theo cả hai phiên bản Centered (`theta = pm.Normal("theta", mu, tau, shape=8)`) và Non-Centered. So sánh số lượng divergence, $$\hat{R}$$ và `ess_bulk` của `tau`.
2. **Chứng minh tương đương phân phối:** Chứng minh rằng nếu $$z \sim \mathcal{N}(0, 1)$$ độc lập với $$(\mu, \tau)$$, thì biến ngẫu nhiên $$\theta = \mu + \tau z$$ có phân phối điều kiện $$\theta \mid \mu, \tau \sim \mathcal{N}(\mu, \tau^2)$$.
3. **Áp dụng cho Varying Slopes:** Viết dạng Non-Centered cho mô hình Varying Slopes ở Bài 9.3 bằng cách dùng ma trận chuẩn tắc $$Z \sim \mathcal{N}(0, 1)$$ nhân với nhân tử Cholesky `chol @ Z`.
