---
layout: post
title: "Bài 3.4: Hamiltonian Monte Carlo (HMC/NUTS) & Chẩn đoán Hội tụ"
chapter: '03'
order: 4
owner: Nguyen Le Linh
lang: vi
categories:
- chapter03
lesson_type: required
---

Trong không gian 100 chiều, một bước nhảy ngẫu nhiên mù quáng của Metropolis gần như chắc chắn rơi ra ngoài vùng có xác suất cao ("tập điển hình" — *typical set*), khiến chuỗi giậm chân tại chỗ. Các công cụ hiện đại như **PyMC**, **Stan** và **NumPyro** giải quyết bài toán này bằng một ý tưởng mượn từ vật lý cơ học cổ điển: **Hamiltonian Monte Carlo (HMC)** và biến thể tự điều chỉnh **No-U-Turn Sampler (NUTS)**.

---

### Video ngắn: Cơ học Hamiltonian trong HMC so với bước nhảy ngẫu nhiên

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/mcmc-metropolis-hmc.mp4"></video>
</div>

Video minh họa trực quan bằng mô phỏng vật lý: so sánh bước đi ngẫu nhiên Metropolis dễ bị từ chối với viên bi HMC trượt không ma sát trong giếng thế năng $$U(\theta) = -\log p(\theta \mid y)$$ nhờ tích phân nhảy cóc (leapfrog) bảo toàn năng lượng.

---

## Mục tiêu học tập

- Hiểu ẩn dụ vật lý của HMC: biến hậu nghiệm thành thế năng $$U(\theta) = -\log \tilde{p}(\theta)$$, bơm động lượng ngẫu nhiên $$p$$ và trượt theo phương trình Hamilton.
- Nắm vai trò của thuật toán **Leapfrog** và cơ chế dừng tự động **NUTS** (No-U-Turn Sampler).
- Sử dụng thành thạo bốn chỉ số chẩn đoán hội tụ bắt buộc trong ArviZ/PyMC: **Trace plot**, **$$\hat{R}$$ (Gelman–Rubin)**, **ESS (Effective Sample Size)** và **Divergent transitions**.

## Kiến thức cần nhớ: Từ Bước đi Ngẫu nhiên sang Động lực học Hamilton

- **Thế năng và Động năng:** Đặt thế năng $$U(\theta) = -\log \tilde{p}(\theta)$$ (đỉnh hậu nghiệm trở thành đáy thung lũng) và động năng $$K(p) = \frac{1}{2} p^T M^{-1} p$$. Tổng cơ năng (Hamiltonian) là $$H(\theta, p) = U(\theta) + K(p)$$.
- **Phương trình Hamilton:**
  $$\frac{d\theta}{dt} = \frac{\partial H}{\partial p} = M^{-1} p, \qquad \frac{dp}{dt} = -\frac{\partial H}{\partial \theta} = \nabla_\theta \log \tilde{p}(\theta).$$
  Nhờ sử dụng **gradient** $$\nabla_\theta \log \tilde{p}(\theta)$$, hạt HMC biết chính xác hướng thung lũng để lướt đi rất xa chỉ trong một lần lấy mẫu mà vẫn giữ tỷ lệ chấp nhận cao!
- **Tích phân nhảy cóc (Leapfrog Integrator):** Rời rạc hóa thời gian bằng bước $$\epsilon$$ theo thứ tự: nửa bước động lượng $$\to$$ trọn bước vị trí $$\to$$ nửa bước động lượng, giúp bảo toàn thể tích không gian pha (symplectic) và độ lệch năng lượng nhỏ.
- **NUTS (Hoffman & Gelman, 2014):** Tự động dừng quỹ đạo ngay khi hạt bắt đầu quay đầu (U-turn), loại bỏ gánh nặng chọn tay số bước $$L$$.

## 1. Bốn trụ cột Chẩn đoán Hội tụ MCMC

Chạy xong MCMC **chưa bao giờ** đồng nghĩa với kết quả đã đáng tin. Trước khi đọc bảng summary, hãy luôn kiểm tra:

![So sánh chuỗi MCMC hội tụ tốt và chuỗi chưa hội tụ]({{ site.baseurl }}/img/chapter_img/chapter03/mcmc_diagnostics.png)

*Hình 3.4. Trái: 3 chuỗi độc lập trộn đều như "con sâu rậm lông" ($$\hat{R} \approx 1.00$$, ESS cao). Phải: các chuỗi trôi dạt tách biệt nhau ($$\hat{R} > 1.2$$) — tuyệt đối không được dùng để suy luận.*

1. **Trace Plot & Rank Plot:** Nhiều chuỗi khởi tạo từ điểm khác nhau phải trộn chồng khít lên nhau, không có xu hướng trôi dạt hay bị kẹt phẳng.
2. **Thống kê Gelman–Rubin ($$\hat{R}$$):** Đo tỷ số giữa phương sai **giữa các chuỗi** và phương sai **trong từng chuỗi**. Ngưỡng chuẩn hiện đại (Vehtari et al., 2021): **$$\hat{R} < 1.01$$** (ngưỡng cổ điển trong Kruschke là $$1.1$$ nhưng nay quá lỏng).
3. **Cỡ mẫu hiệu dụng (ESS — Effective Sample Size):** Vì các mẫu MCMC có tự tương quan $$\rho_k$$ ở độ trễ $$k$$, lượng thông tin thực sự của $$N$$ mẫu chỉ tương đương:
   $$\text{ESS} = \frac{N}{1 + 2\sum_{k=1}^{\infty} \rho_k}.$$
   Nên đạt $$\text{ESS}_{\text{bulk}} > 400$$ (và $$\text{ESS}_{\text{tail}} > 400$$) cho mọi tham số; nếu cần biên 95% HDI rất ổn định, Kruschke khuyến nghị ESS cỡ vài nghìn trở lên.
4. **Divergent Transitions (Chuyển trạng thái phân kỳ):** Đặc trưng cực quý của HMC/NUTS! Khi độ cong hậu nghiệm quá gắt (như phễu Neal ở Chương 9), bước nhảy Leapfrog bị văng năng lượng tạo ra **divergence**. Dù chỉ có vài divergence cũng là tín hiệu cảnh báo cấu trúc hình học mô hình cần được tái tham số hóa.

### Ví dụ cầm tay chỉ việc: Chẩn đoán chuỗi với PyMC và ArviZ

```python
import pymc as pm
import arviz as az

with pm.Model() as model:
    theta = pm.Beta("theta", alpha=2, beta=2)
    y_obs = pm.Binomial("y_obs", n=9, p=theta, observed=6)
    idata = pm.sample(draws=2000, tune=1000, chains=4, target_accept=0.9, random_seed=42)

summary = az.summary(idata, var_names=["theta"], hdi_prob=0.95)
print(summary[["mean", "sd", "hdi_2.5%", "hdi_97.5%", "ess_bulk", "ess_tail", "r_hat"]])
print("Số divergence:", int(idata.sample_stats["diverging"].sum()))
```

---

## Bài tập thực hành

1. **Tự cài đặt Leapfrog 1 chiều:** Cho thế năng $$U(\theta) = \frac{1}{2}\theta^2$$ (tương ứng chuẩn tắc $$\mathcal{N}(0,1)$$). Viết 10 dòng Python mô phỏng 100 bước Leapfrog từ $$(\theta_0, p_0) = (0, 1)$$ với $$\epsilon = 0.2$$ và $$\epsilon = 1.9$$. Quan sát tổng năng lượng $$H = \frac{1}{2}(\theta^2 + p^2)$$ ở hai trường hợp.
2. **Tính tay ESS:** Một chuỗi dài $$N = 4000$$ có tự tương quan suy giảm theo cấp số nhân $$\rho_k = 0.8^k$$. Dùng công thức chuỗi hình học để tính $$\text{ESS}$$ và cho biết chuỗi này tương đương bao nhiêu mẫu độc lập.
3. **Chẩn đoán thực tế:** Chạy đoạn mã PyMC ở trên với `draws=50, tune=20` rồi tăng lên `draws=2000, tune=1000`. So sánh $$\hat{R}$$, `ess_bulk`, `ess_tail` và độ ổn định của biên 95% HDI giữa hai lần chạy.
