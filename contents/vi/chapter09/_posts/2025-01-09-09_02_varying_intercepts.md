---
layout: post
title: "Bài 9.2: Mô hình Hệ số chặn Biến thiên (Varying Intercepts)"
chapter: '09'
order: 2
owner: Nguyen Le Linh
lang: vi
categories:
- chapter09
lesson_type: required
---

Khi khảo sát ảnh hưởng của số giờ tự học $$x$$ đến điểm thi $$y$$ trên 30 lớp học khác nhau, mỗi lớp có một mặt bằng nền $$\alpha_j$$ riêng (do giáo viên, điều kiện cơ sở vật chất), nhưng tốc độ tăng điểm theo mỗi giờ học $$\beta$$ có thể khá tương đồng. **Mô hình hệ số chặn biến thiên (Varying Intercepts)** cho phép mỗi nhóm có đường hồi quy song song riêng với độ cao $$\alpha_j$$ được học chung qua phân phối quần thể.

---
### Video ngắn: Hệ số chặn biến thiên & Chỉ số ICC

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/varying-intercepts-icc.mp4"></video>
</div>

Video dài khoảng 23 giây (có thuyết minh tiếng Việt): 4 đường hồi quy song song tách nhau theo độ lệch liên nhóm σ_α cùng đồng hồ chỉ số tương quan nội nhóm ICC cập nhật theo thời gian thực.

---


## Mục tiêu học tập

- Viết đầy đủ mô hình sinh dữ liệu cho hồi quy tuyến tính có hệ số chặn biến thiên.
- Hiểu cách tách tổng phương sai thành phương sai **giữa các nhóm** ($$\sigma_\alpha^2$$) và phương sai **trong từng nhóm** ($$\sigma^2$$) qua hệ số tương quan nội nhóm **ICC**.
- Cài đặt và diễn giải mô hình Varying Intercepts bằng PyMC.

## Kiến thức cần nhớ: Hệ số tương quan nội nhóm (ICC)

- **Mô hình sinh dữ liệu:**
  $$y_i \sim \mathcal{N}(\mu_i, \sigma^2), \qquad \mu_i = \alpha_{g[i]} + \beta x_i, \qquad \alpha_j \sim \mathcal{N}(\mu_\alpha, \sigma_\alpha^2).$$
- **Siêu tiền nghiệm:** $$\mu_\alpha \sim \mathcal{N}(0, 10),\ \sigma_\alpha \sim \operatorname{HalfNormal}(5),\ \beta \sim \mathcal{N}(0, 5),\ \sigma \sim \operatorname{HalfNormal}(5)$$.
- **Intraclass Correlation Coefficient (ICC):**
  $$\text{ICC} = \frac{\sigma_\alpha^2}{\sigma_\alpha^2 + \sigma^2}.$$
  ICC đo tỷ lệ phương sai của $$y$$ đến từ sự khác biệt giữa các nhóm. Nếu $$\text{ICC} \approx 0.45$$, gần một nửa biến thiên đến từ cấp độ nhóm — bỏ qua cấu trúc nhóm sẽ làm sai lệch nghiêm trọng độ bất định!

![Mô hình Varying Intercepts với hệ số góc chung beta và nền nhóm alpha_j]({{ site.baseurl }}/img/chapter_img/chapter09/varying_intercepts.png)

*Hình 9.2. Các đường hồi quy có chung độ dốc $$\beta = 1.6$$ nhưng khác nhau ở hệ số chặn $$\alpha_j$$ theo từng nhóm.*

## 1. Ví dụ cầm tay chỉ việc & Cài đặt PyMC

Giả sử ta có 4 trường học với $$\sigma_\alpha = 3.0$$ và nhiễu trong trường $$\sigma = 1.0$$. Khi đó $$\text{ICC} = \frac{3^2}{3^2 + 1^2} = 0.90$$ — tức 90% biến thiên điểm nền nằm ở sự chênh lệch giữa các trường.

```python
import pymc as pm

with pm.Model() as varying_intercept_model:
    # Hyperpriors
    mu_a = pm.Normal("mu_a", mu=0, sigma=10)
    sigma_a = pm.HalfNormal("sigma_a", sigma=5)
    # Varying intercepts
    alpha = pm.Normal("alpha", mu=mu_a, sigma=sigma_a, shape=n_groups)
    # Shared slope & noise
    beta = pm.Normal("beta", mu=0, sigma=5)
    sigma = pm.HalfNormal("sigma", sigma=5)

    mu = alpha[group_idx] + beta * x_data
    y_obs = pm.Normal("y_obs", mu=mu, sigma=sigma, observed=y_data)
    idata = pm.sample(2000, tune=1000, target_accept=0.9, random_seed=42)
```

---

## Bài tập thực hành

1. **Tính ICC:** Một mô hình cho hậu nghiệm $$\sigma_\alpha = 1.5$$ và $$\sigma = 2.0$$. Tính ICC và giải thích ý nghĩa thực tế của con số này.
2. **Dự báo cho nhóm mới hoàn toàn:** Nếu xuất hiện một lớp học mới thứ 31 chưa có học sinh nào trong tập huấn luyện, bạn sẽ rút $$\alpha_{31}$$ từ đâu để dự báo hậu nghiệm?
3. **So sánh với dummy variable:** Vì sao mô hình Varying Intercepts thường cho dự báo ngoài mẫu tốt hơn hồi quy thường dùng biến giả (one-hot encoding) cho từng nhóm?
