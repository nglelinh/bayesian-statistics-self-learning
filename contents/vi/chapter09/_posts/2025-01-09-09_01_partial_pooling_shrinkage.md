---
layout: post
title: "Bài 9.1: Pooling, No-Pooling & Hiệu ứng Co cụm (Partial Pooling & Shrinkage)"
chapter: '09'
order: 1
owner: Nguyen Le Linh
lang: vi
categories:
- chapter09
lesson_type: required
---

Giả sử bạn đánh giá tỷ lệ hồi phục sau phẫu thuật tim của 8 bệnh viện. Bệnh viện G1 chỉ mới mổ 5 ca và thành công 4 ca (tỷ lệ thô $$80\%$$), trong khi bệnh viện G8 đã mổ 120 ca và thành công 59 ca ($$49.2\%$$). Bạn có thực sự tin G1 giỏi gần gấp đôi G8, hay con số 80% chỉ là nhiễu của cỡ mẫu quá nhỏ? **Mô hình phân cấp (Hierarchical / Multilevel Models)** giải bài toán này một cách tự nhiên bằng cơ chế **chia sẻ thông tin (partial pooling)** và **hiệu ứng co cụm (shrinkage)**.

---

### Video ngắn: Hiệu ứng Co cụm (Shrinkage) trong Mô hình Phân cấp

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/hierarchical-shrinkage.mp4"></video>
</div>

Video minh họa trực quan cách 8 nhóm có cỡ mẫu khác nhau tự động "co" về trung bình quần thể $$\mu$$ khi thay đổi độ phân tán liên nhóm $$\tau$$: nhóm ít dữ liệu chịu lực kéo mạnh hơn hẳn nhóm nhiều dữ liệu.

---

## Mục tiêu học tập

- So sánh ba chiến lược ước lượng cho dữ liệu phân nhóm: **Complete Pooling**, **No Pooling**, và **Partial Pooling**.
- Hiểu cơ chế toán học của **hyperprior** và **shrinkage**: nhóm càng ít dữ liệu hoặc càng cực đoan càng bị kéo mạnh về trung bình quần thể.
- Nhận ra vì sao *shrinkage* giúp giảm sai số dự báo ngoài mẫu (nghịch lý Stein).

## Kiến thức cần nhớ: Cấu trúc 2 Tầng của Mô hình Phân cấp

- **Tầng quan sát (Likelihood):** $$y_j \sim \operatorname{Binomial}(n_j, \theta_j)$$ với mỗi nhóm $$j = 1, \dots, J$$.
- **Tầng quần thể (Adaptive Prior):** Thay vì cố định prior cho từng $$\theta_j$$, ta coi mọi $$\theta_j$$ cùng rút từ một phân phối chung có siêu tham số (hyperparameters) chưa biết — ví dụ $$\operatorname{logit}(\theta_j) \sim \mathcal{N}(\mu, \tau^2)$$.
- **Tầng siêu tiền nghiệm (Hyperprior):** $$\mu \sim \mathcal{N}(0, 1.5), \quad \tau \sim \operatorname{HalfNormal}(1)$$. Khi $$\tau \to 0$$ ta quay về *complete pooling*; khi $$\tau \to \infty$$ ta quay về *no pooling*. Dữ liệu của **tất cả các nhóm** cùng nhau ước lượng $$\tau$$!

## 1. Ví dụ cầm tay chỉ việc: Phép tính co cụm trên 8 bệnh viện

Trong mô hình liên hợp phân cấp Beta–Binomial (Kruschke, Chương 9) với trung bình quần thể $$\mu = 0.50$$ và độ tập trung ước lượng $$\kappa = 12$$ (tương đương 12 ca "ảo" từ quần thể), ước lượng hậu nghiệm của nhóm $$j$$ có $$k_j$$ ca thành công trên $$n_j$$ ca là trung bình trọng số:

$$\hat{\theta}_j = \frac{k_j + \kappa \mu}{n_j + \kappa} = \frac{n_j}{n_j + \kappa}\cdot \frac{k_j}{n_j} + \frac{\kappa}{n_j + \kappa}\cdot \mu.$$

- **Bệnh viện G1 ($$n_1 = 5, k_1 = 4 \implies 80\%$$):** $$\hat{\theta}_1 = \frac{4 + 12(0.5)}{5 + 12} = \frac{10}{17} \approx 58.8\%$$ — bị co mạnh tới **21.2 điểm phần trăm** về phía $$50\%$$!
- **Bệnh viện G8 ($$n_8 = 120, k_8 = 59 \implies 49.2\%$$):** $$\hat{\theta}_8 = \frac{59 + 6}{120 + 12} = \frac{65}{132} \approx 49.24\%$$ — hầu như không đổi vì dữ liệu riêng đã rất dồi dào.

![Hiệu ứng Shrinkage trên 8 nhóm có cỡ mẫu khác nhau]({{ site.baseurl }}/img/chapter_img/chapter09/partial_pooling_shrinkage.png)

*Hình 9.1. Mũi tên chỉ hướng co cụm từ tỷ lệ thô (no pooling, chấm đỏ) sang ước lượng phân cấp (partial pooling, ô vuông xanh). Các nhóm ít mẫu (G1–G4) co mạnh hơn hẳn các nhóm lớn (G7–G8).*

### Tương tác: Trải nghiệm Partial Pooling & Shrinkage

<div data-demo="pooling-explainer" data-data="schools" data-lang="vi"></div>
<script src="{{ '/public/js/explainers/bayes-explainer.js' | relative_url }}"></script>

---

## Bài tập thực hành

1. **Tính tay hệ số co cụm:** Với $$\mu = 0.50, \kappa = 12$$, tính ước lượng partial pooling cho nhóm G2 ($$n_2 = 8, k_2 = 2$$) và so sánh với trường hợp $$\kappa = 40$$ (các nhóm rất đồng nhất).
2. **Hai cực trị của $$\tau$$:** Giải thích bằng công thức điều gì xảy ra với $$\hat{\theta}_j$$ khi $$\tau \to 0$$ và khi $$\tau \to \infty$$.
3. **Mô phỏng sai số dự báo:** Tạo 20 nhóm có xác suất thực $$\theta_j \sim \operatorname{Beta}(10, 10)$$, mỗi nhóm rút $$n_j = 8$$ mẫu. Tính tổng sai số bình phương (MSE) của No-Pooling, Complete-Pooling và Partial-Pooling so với $$\theta_j$$ thực.
