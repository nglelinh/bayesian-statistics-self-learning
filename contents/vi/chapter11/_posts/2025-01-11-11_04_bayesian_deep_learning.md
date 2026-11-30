---
layout: post
title: "Bài 11.4: Học sâu Bayes & Lượng hóa Bất định (BNN, MC Dropout, Deep Ensembles)"
chapter: '11'
order: 4
owner: Nguyen Le Linh
lang: vi
categories:
- chapter11
lesson_type: required
---

Một mạng nơ-ron chuẩn được huấn luyện trên ảnh chó và mèo đôi khi vẫn tự tin **99.8% là "mèo"** khi gặp một bức ảnh hoàn toàn xa lạ như chiếc xe tăng hay nhiễu trắng! Nguyên nhân là mạng nơ-ron thông thường chỉ tìm một điểm ước lượng trọng số (MAP/MLE) mà bỏ qua toàn bộ độ bất định của tham số. **Học sâu Bayes (Bayesian Deep Learning — BDL)** đưa tư duy phân phối hậu nghiệm lên trọng số mạng nơ-ron để mô hình biết khi nào cần nói **"Tôi không chắc chắn"**.

---
### Video ngắn: Học sâu Bayes: Phân tách Aleatoric & Epistemic

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/bdl-epistemic-aleatoric.mp4"></video>
</div>

Video dài khoảng 31 giây (có thuyết minh tiếng Việt): 5 mạng nơ-ron Ensemble/MC Dropout khớp khít trên vùng dữ liệu nhưng tách tỏa mạnh ở khoảng trống, làm bất định Epistemic tăng vọt.

---


## Mục tiêu học tập

- Phân biệt hai loại bất định cốt lõi trong học máy: **Bất định Ngẫu nhiên (Aleatoric Uncertainty)** và **Bất định Nhận thức (Epistemic Uncertainty)**.
- Hiểu cách mạng nơ-ron Bayes (BNN) đặt prior $$p(\mathbf{W})$$ lên trọng số (và mối liên hệ trực tiếp với **Weight Decay / L2 Regularization**).
- Nắm ba phương pháp thực tế dễ triển khai trong công nghiệp: **Laplace Approximation**, **Monte Carlo Dropout**, và **Deep Ensembles**.

## Kiến thức cần nhớ: Hai nguồn Bất định và Ba công cụ Thực chiến

- **Aleatoric vs. Epistemic Uncertainty:**
  - *Aleatoric (nhiễu dữ liệu vốn có):* Không giảm đi dù có thêm dữ liệu (ví dụ cảm biến mờ, nhãn trùng lặp).
  - *Epistemic (thiếu dữ liệu / thiếu hiểu biết mô hình):* Cao vọt ở vùng ngoài phân phối huấn luyện (*Out-of-Distribution — OOD*) và thu hẹp khi thu thập thêm dữ liệu ở vùng đó!
- **Dự báo hậu nghiệm trong BNN:**
  $$p(y_* \mid x_*, D) = \int p(y_* \mid x_*, \mathbf{W})\,p(\mathbf{W} \mid D)\,d\mathbf{W} \approx \frac{1}{M}\sum_{m=1}^{M} p(y_* \mid x_*, \mathbf{W}^{(m)}).$$
- **Ba xấp xỉ thực tế thay cho MCMC toàn mạng:**
  1. **MC Dropout (Gal & Ghahramani, 2016):** Giữ nguyên tầng Dropout **bật ngay cả lúc suy luận (inference)**, chạy $$M = 30\text{–}50$$ lần forward pass rồi lấy trung bình và phương sai — tương đương xấp xỉ biến phân!
  2. **Deep Ensembles (Lakshminarayanan et al., 2017):** Huấn luyện $$M = 5\text{–}10$$ mạng độc lập từ các hạt giống khởi tạo ngẫu nhiên khác nhau để khám phá nhiều đỉnh hậu nghiệm khác nhau (đa đỉnh).
  3. **Last-Layer Laplace:** Chỉ áp dụng xấp xỉ Laplace (Bài 3.2) lên tầng tuyến tính cuối cùng — cực nhanh và hiệu chỉnh xác suất rất tốt.

![Phân tách Bất định Aleatoric và Epistemic trong Học sâu Bayes]({{ site.baseurl }}/img/chapter_img/chapter11/bdl_uncertainty.png)

*Hình 11.4. Trong vùng có dữ liệu huấn luyện, bất định nhỏ và chủ yếu là nhiễu aleatoric; ở khoảng trống $$[-0.6, 0.6]$$ và ngoài biên, bất định epistemic tự động tăng vọt cảnh báo mô hình đang ngoại suy.*

---

## Bài tập thực hành

1. **Phân loại bất định:** Trong bài toán chẩn đoán X-quang phổi, hãy nêu một ví dụ cụ thể về *aleatoric uncertainty* và một ví dụ về *epistemic uncertainty*.
2. **Tổng phương sai (Law of Total Variance):** Với $$M$$ lần chạy MC Dropout trả về cặp $$(\mu_m(x), \sigma_m^2(x))$$, viết công thức tách tổng phương sai dự báo thành phần aleatoric $$\frac{1}{M}\sum \sigma_m^2(x)$$ và phần epistemic $$\operatorname{Var}_m(\mu_m(x))$$.
3. **Thực hành PyTorch/NumPy:** Huấn luyện một mạng MLP nhỏ có Dropout trên hàm $$y = \sin(x) + \epsilon$$ trên đoạn $$[-2, -0.5] \cup [0.5, 2]$$, sau đó chạy 50 lần MC Dropout trên toàn đoạn $$[-3, 3]$$ và kiểm chứng dải bất định phình to tại khoảng trống giữa.
