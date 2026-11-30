---
layout: post
title: "Bài 11.2: Tối ưu hóa Bayes (Bayesian Optimization) & Hàm Thu nhận"
chapter: '11'
order: 2
owner: Nguyen Le Linh
lang: vi
categories:
- chapter11
lesson_type: required
---

Giả sử bạn cần tìm tổ hợp siêu tham số tối ưu cho một mô hình học sâu hoặc công thức pha chế vật liệu mới, trong đó **mỗi lần thử tốn 4 tiếng GPU hoặc hàng nghìn đô la thí nghiệm** và bạn **không hề có đạo hàm** của hàm mục tiêu $$f(x)$$. Grid search hay Random search quá lãng phí. **Tối ưu hóa Bayes (Bayesian Optimization)** giải bài toán hộp đen tốn kém này bằng cách ghép **Mô hình thay thế (Surrogate Model — thường là GP)** với **Hàm thu nhận (Acquisition Function)** để quyết định điểm thử tiếp theo thông minh nhất!

---
### Video ngắn: Tối ưu hóa Bayes với Mô hình GP & Hàm UCB

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/bayesian-optimization-ucb.mp4"></video>
</div>

Video dài khoảng 26 giây (có thuyết minh tiếng Việt): vòng lặp Bayesian Optimization dùng GP thay thế và cực đại hàm thu nhận UCB để khóa trúng cực đại toàn cục chỉ sau 6 lần đánh giá.

---


## Mục tiêu học tập

- Hiểu kiến trúc vòng lặp 2 thành phần của Bayesian Optimization: **GP Surrogate** + **Acquisition Function**.
- Phân biệt hai hàm thu nhận phổ biến nhất: **Upper Confidence Bound (UCB)** và **Expected Improvement (EI)**.
- Giải thích cách hàm thu nhận cân bằng giữa **khai thác vùng có trung bình cao** và **khám phá vùng có bất định lớn**.

## Kiến thức cần nhớ: Surrogate Model và Acquisition Function

Sau $$t$$ lần đánh giá $$\{(x_i, y_i)\}_{i=1}^t$$, GP cho ta trung bình hậu nghiệm $$\mu_t(x)$$ và độ lệch chuẩn $$\sigma_t(x)$$ tại mọi điểm ứng viên $$x$$:
- **Upper Confidence Bound (UCB):**
  $$\operatorname{UCB}(x) = \mu_t(x) + \kappa\,\sigma_t(x).$$
  Tham số $$\kappa > 0$$ (ví dụ $$\kappa = 2$$) điều chỉnh độ "tò mò": $$\kappa$$ nhỏ thiên về khai thác đỉnh đã biết, $$\kappa$$ lớn ưu tiên khám phá vùng trống.
- **Expected Improvement (EI):** Đo kỳ vọng mức cải thiện vượt qua giá trị tốt nhất hiện có $$f^+ = \max_{i \le t} y_i$$:
  $$\operatorname{EI}(x) = \mathbb{E}\!\left[\max(f(x) - f^+,\ 0)\right] = (\mu_t(x) - f^+)\Phi(Z) + \sigma_t(x)\phi(Z), \quad Z = \frac{\mu_t(x) - f^+}{\sigma_t(x)}.$$
- **Chọn điểm thử tiếp theo:** $$x_{t+1} = \arg\max_x \alpha_t(x)$$, đánh giá hàm hộp đen $$y_{t+1} = f(x_{t+1})$$, cập nhật GP và lặp lại!

![Tối ưu hóa Bayes với mô hình thay thế GP và hàm thu nhận UCB]({{ site.baseurl }}/img/chapter_img/chapter11/bayesian_optimization_ucb.png)

*Hình 11.2. Trên: hàm mục tiêu ẩn (nét chấm), mô hình GP thay thế (xanh) và 4 điểm đã thử (đỏ). Dưới: hàm thu nhận UCB đạt cực đại tại $$x^*$$ — điểm kết hợp cả kỳ vọng cao lẫn độ bất định lớn.*

---

## Bài tập thực hành

1. **Tính tay UCB và EI:** Tại một vòng lặp với $$f^+ = 1.2$$, điểm $$A$$ có $$(\mu_A = 1.15, \sigma_A = 0.05)$$ và điểm $$B$$ có $$(\mu_B = 1.00, \sigma_B = 0.30)$$. Điểm nào được chọn theo $$\operatorname{UCB}$$ với $$\kappa = 2$$?
2. **Khi nào KHÔNG nên dùng Bayesian Optimization?** Nêu 2 tình huống thực tế (ví dụ hàm đánh giá cực rẻ, hoặc không gian 500 chiều) khiến Bayesian Optimization chuẩn kém hiệu quả hơn tối ưu gradient hoặc tìm kiếm ngẫu nhiên.
3. **Cài đặt 20 dòng Python:** Viết vòng lặp Bayesian Optimization 1D tìm cực đại của $$f(x) = \sin(1.2x) + 0.4\cos(2.5x)$$ trên $$[0, 6]$$ dùng `scipy` / NumPy và ghi nhận số bước cần để đạt sai số dưới $$0.02$$.
