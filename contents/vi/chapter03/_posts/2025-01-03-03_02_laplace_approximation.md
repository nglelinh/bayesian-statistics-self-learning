---
layout: post
title: "Bài 3.2: Xấp xỉ Laplace (Quadratic Approximation)"
chapter: '03'
order: 2
owner: Nguyen Le Linh
lang: vi
categories:
- chapter03
lesson_type: required
---

Xấp xỉ lưới ở Chương 2 hoạt động hoàn hảo trong 1–2 chiều, nhưng hoàn toàn sụp đổ khi mô hình có 10 hay 50 tham số. Trước khi dùng đến MCMC, các nhà thống kê (từ Pierre-Simon Laplace thế kỷ 18 đến hàm `quap()` trong *Statistical Rethinking*) phát hiện một hiện tượng đáng kinh ngạc: khi cỡ mẫu đủ lớn, đỉnh của hầu hết phân phối hậu nghiệm trơn đều trông giống một **hình chuông Gaussian**.

---
### Video ngắn: Xấp xỉ Laplace hội tụ khi cỡ mẫu n tăng

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/laplace-quadratic-approx.mp4"></video>
</div>

Video dài khoảng 28 giây (có thuyết minh tiếng Việt): so sánh đường chuẩn Gaussian Laplace tại đỉnh MAP với phân phối Beta chính xác khi tăng cỡ mẫu n từ 6 → 9 → 30 → 75 kèm độ cong Hessian H cập nhật trực tiếp.

---


## Mục tiêu học tập

- Hiểu ý tưởng khai triển Taylor bậc 2 quanh điểm MAP của $$\log p(\theta \mid y)$$.
- Tự tính tay được xấp xỉ Laplace cho mô hình Beta–Binomial và đối chiếu với hậu nghiệm chính xác.
- Nhận diện rõ khi nào xấp xỉ Laplace chính xác và khi nào nó thất bại (mẫu nhỏ, biên tham số, hậu nghiệm đa đỉnh).

## Kiến thức cần nhớ: Định lý Bernstein–von Mises và Khai triển Taylor

- **Độ cong quyết định độ bất định:** Log-hậu nghiệm $$\ell(\theta) = \log p(\theta \mid y)$$ đạt cực đại tại $$\hat{\theta}_{\text{MAP}}$$ (nơi đạo hàm bậc nhất $$\ell'(\hat{\theta}_{\text{MAP}}) = 0$$). Độ cong âm $$H = -\ell''(\hat{\theta}_{\text{MAP}})$$ càng lớn (đỉnh càng nhọn), phương sai hậu nghiệm $$\sigma^2 \approx 1/H$$ càng nhỏ.
- **Công thức xấp xỉ bậc hai (Quadratic Approximation):**
  $$\log p(\theta \mid y) \approx \log p(\hat{\theta}_{\text{MAP}} \mid y) - \frac{1}{2} H (\theta - \hat{\theta}_{\text{MAP}})^2 \implies \theta \mid y \approx \mathcal{N}\!\left(\hat{\theta}_{\text{MAP}},\ H^{-1}\right).$$
- **Trong nhiều chiều:** Với vector tham số $$\boldsymbol{\theta} \in \mathbb{R}^d$$, ma trận hiệp phương sai xấp xỉ là nghịch đảo của ma trận Hessian âm: $$\boldsymbol{\Sigma} = \left[-\nabla^2 \log p(\boldsymbol{\theta} \mid y)\big\vert_{\hat{\boldsymbol{\theta}}_{\text{MAP}}}\right]^{-1}$$.

## 1. Ví dụ cầm tay chỉ việc: Xấp xỉ Laplace cho bài toán tung đồng xu

Giả sử prior là $$\operatorname{Beta}(1, 1)$$ (đều) và ta quan sát $$k = 6$$ mặt ngửa trong $$n = 9$$ lần tung. Hậu nghiệm chính xác là $$\operatorname{Beta}(7, 4)$$, có hàm log-hậu nghiệm (bỏ hằng số):

$$\ell(\theta) = 6 \ln \theta + 3 \ln(1 - \theta).$$

1. **Tìm điểm MAP:** Giải $$\ell'(\theta) = \frac{6}{\theta} - \frac{3}{1-\theta} = 0 \implies \hat{\theta}_{\text{MAP}} = \frac{6}{9} \approx 0.667$$.
2. **Tính đạo hàm bậc hai (Hessian):**
   $$\ell''(\theta) = -\frac{6}{\theta^2} - \frac{3}{(1-\theta)^2}.$$
   Tại $$\hat{\theta} = 2/3$$: $$H = -\ell''(2/3) = \frac{6}{(2/3)^2} + \frac{3}{(1/3)^2} = 13.5 + 27 = 40.5$$.
3. **Suy ra xấp xỉ Gaussian:** Độ lệch chuẩn $$\hat{\sigma} = 1/\sqrt{40.5} \approx 0.157$$, nên Laplace cho $$\theta \mid y \approx \mathcal{N}(0.667,\ 0.157^2)$$.

![So sánh Xấp xỉ Laplace và Beta chính xác khi n=9 và n=30]({{ site.baseurl }}/img/chapter_img/chapter03/laplace_approximation.png)

*Hình 3.2. Với $$n=9$$ (trái), xấp xỉ Laplace hơi đối xứng quá mức và tràn nhẹ qua $$\theta=1$$; khi tăng lên $$n=30$$ (phải), đường nét đứt Laplace gần như trùng khít với phân phối Beta chính xác.*

## 2. Khi nào Xấp xỉ Laplace thất bại?

Dù cực nhanh (chỉ cần tối ưu hóa tìm cực đại và tính Hessian), xấp xỉ Laplace có ba điểm mù lớn:
1. **Phân phối lệch mạnh hoặc gần biên:** Ví dụ tham số độ lệch chuẩn $$\sigma > 0$$ hay xác suất $$p \approx 0.01$$ — đường cong Gaussian có thể gán xác suất cho giá trị âm vô nghĩa.
2. **Hậu nghiệm đa đỉnh (multimodal):** Khai triển Taylor cục bộ quanh một đỉnh sẽ mù hoàn toàn với các đỉnh còn lại (rất phổ biến trong mô hình hỗn hợp ở Chương 10).
3. **Hình học hình phễu (Neal's Funnel):** Trong mô hình phân cấp (Chương 9), độ cong thay đổi dữ dội theo vùng nên một ma trận Hessian duy nhất không thể đại diện cho toàn bộ hậu nghiệm.

### Tương tác: So sánh lưới chính xác với xấp xỉ trơn

<div data-demo="grid-explainer" data-lang="vi" data-prior="flat" data-k="6" data-n="9" data-points="100"></div>
<script src="{{ '/public/js/explainers/bayes-explainer.js' | relative_url }}"></script>

---

## Bài tập thực hành

1. **Tính tay cho mô hình Gamma–Poisson:** Giả sử $$y_1, \dots, y_n \sim \operatorname{Poisson}(\lambda)$$ với tổng $$S = \sum y_i = 20, n = 4$$ và prior $$\lambda \sim \operatorname{Gamma}(2, 1)$$. Tìm $$\hat{\lambda}_{\text{MAP}}$$, tính $$H = -\ell''(\hat{\lambda}_{\text{MAP}})$$ và viết phân phối Laplace xấp xỉ.
2. **Biến đổi sang thang không bị chặn:** Nếu đặt $$\phi = \operatorname{logit}(\theta) = \ln\frac{\theta}{1-\theta}$$, vì sao xấp xỉ Laplace trên $$\phi$$ thường chính xác hơn nhiều so với trên $$\theta \in (0, 1)$$?
3. **Thực hành Python:** Dùng `scipy.optimize.minimize` để tìm MAP và nghịch đảo Hessian cho bài toán hồi quy logistic 1 biến trên 30 điểm dữ liệu mô phỏng.
