---
layout: post
title: "Bài 9.3: Hệ số góc Biến thiên & Prior LKJ cho Tương quan"
chapter: '09'
order: 3
owner: Nguyen Le Linh
lang: vi
categories:
- chapter09
lesson_type: required
---

Trong một chuỗi quán cà phê (ví dụ kinh điển của McElreath), quán nào có thời gian chờ buổi sáng vốn đã rất lâu (hệ số chặn $$\alpha_j$$ cao) thường lại giảm thời gian chờ mạnh hơn hẳn vào buổi chiều (hệ số góc $$\beta_j$$ âm sâu hơn). Nghĩa là **hệ số chặn và hệ số góc không chỉ biến thiên theo nhóm — chúng còn tương quan với nhau**!

---
### Video ngắn: Hệ số góc biến thiên & Prior LKJ(η)

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/varying-slopes-lkj.mp4"></video>
</div>

Video dài khoảng 28 giây (có thuyết minh tiếng Việt): đường mật độ LKJ(η) biến đổi khi η tăng 1 → 2 → 6, kết hợp 4 đường hồi quy xoay độ dốc theo tương quan ρ từ −0.85 sang +0.85.

---


## Mục tiêu học tập

- Mở rộng mô hình phân cấp sang **Varying Intercepts & Varying Slopes** dùng phân phối chuẩn đa biến (Multivariate Normal).
- Hiểu cấu trúc phân rã ma trận hiệp phương sai $$\mathbf{\Sigma} = \operatorname{diag}(\boldsymbol{\sigma})\,\mathbf{R}\,\operatorname{diag}(\boldsymbol{\sigma})$$ và vai trò của **prior LKJ($$\eta$$)** cho ma trận tương quan $$\mathbf{R}$$.
- Nắm lợi ích của **tương quan chéo (borrowing strength across parameters)** trong suy luận phân cấp.

## Kiến thức cần nhớ: Ma trận Hiệp phương sai và LKJ Prior

- **Mô hình song biến cho từng nhóm $$j$$:**
  $$\begin{pmatrix} \alpha_j \\ \beta_j \end{pmatrix} \sim \mathcal{N}\!\left(\begin{pmatrix} \mu_\alpha \\ \mu_\beta \end{pmatrix},\ \mathbf{\Sigma}\right), \qquad \mathbf{\Sigma} = \begin{pmatrix} \sigma_\alpha & 0 \\ 0 & \sigma_\beta \end{pmatrix} \begin{pmatrix} 1 & \rho \\ \rho & 1 \end{pmatrix} \begin{pmatrix} \sigma_\alpha & 0 \\ 0 & \sigma_\beta \end{pmatrix}.$$
- **LKJ Correlation Prior $$\mathbf{R} \sim \operatorname{LKJ}(\eta)$$:** Trong 2 chiều, mật độ tỷ lệ với $$(1 - \rho^2)^{\eta - 1}$$:
  - $$\eta = 1$$: phân phối đều trên $$[-1, 1]$$ (mọi mức tương quan đều khả dĩ như nhau).
  - $$\eta = 2$$: ưu tiên nhẹ các tương quan vừa phải, đẩy nhẹ xác suất ra khỏi hai cực đoan $$\pm 1$$ (khuyến nghị mặc định trong PyMC/Stan).
  - $$\eta = 4$$ trở lên: ép mạnh ma trận tương quan về gần ma trận đơn vị.

![Prior LKJ và các đường hồi quy có hệ số chặn & hệ số góc tương quan âm]({{ site.baseurl }}/img/chapter_img/chapter09/varying_slopes_lkj.png)

*Hình 9.3. Trái: phân phối LKJ trên $$\rho$$ với $$\eta = 1, 2, 4$$. Phải: 4 nhóm có hệ số chặn $$\alpha_j$$ và độ dốc $$\beta_j$$ tương quan âm — nhóm xuất phát càng cao thì độ dốc càng thoải.*

## 1. Cài đặt chuẩn bằng `pm.LKJCholeskyCov` trong PyMC

```python
import pymc as pm

with pm.Model() as varying_slopes_model:
    chol, corr, stds = pm.LKJCholeskyCov(
        "chol", n=2, eta=2.0, sd_dist=pm.Exponential.dist(1.0), compute_corr=True
    )
    mu_ab = pm.Normal("mu_ab", mu=[5.0, 1.0], sigma=[3.0, 1.0], shape=2)
    ab = pm.MvNormal("ab", mu=mu_ab, chol=chol, shape=(n_groups, 2))

    mu = ab[group_idx, 0] + ab[group_idx, 1] * x_data
    sigma = pm.Exponential("sigma", 1.0)
    y_obs = pm.Normal("y_obs", mu=mu, sigma=sigma, observed=y_data)
```

---

## Bài tập thực hành

1. **Giải thích mật độ LKJ:** Với $$\eta = 2$$ trong 2 chiều, hãy tính tỷ số mật độ giữa $$\rho = 0$$ và $$\rho = 0.8$$ bằng công thức $$p(\rho) \propto (1 - \rho^2)^{\eta - 1}$$.
2. **Tại sao không đặt prior độc lập cho $$\alpha_j$$ và $$\beta_j$$?** Hãy nêu một ví dụ thực tế (y học, giáo dục hoặc kinh doanh) trong đó việc ước lượng thêm tương quan $$\rho$$ giúp cải thiện dự báo cho nhóm ít dữ liệu.
3. **Kiểm tra ma trận tương quan hậu nghiệm:** Từ mô hình PyMC trên, viết mã ArviZ trích xuất 95% HDI của `corr[0, 1]` để kiểm tra xem tương quan giữa $$\alpha_j$$ và $$\beta_j$$ có khác 0 một cách rõ rệt hay không.
