---
layout: post
title: "Bài 10.1: Quá trình Gaussian (Gaussian Processes) & Hàm Nhân (Kernels)"
chapter: '10'
order: 1
owner: Nguyen Le Linh
lang: vi
categories:
- chapter10
lesson_type: required
---

Ở hồi quy tuyến tính hay đa thức, ta đặt phân phối prior lên một số hữu hạn hệ số $$\beta_0, \beta_1, \dots, \beta_p$$ — nghĩa là ép hàm cần tìm nằm trong một khuôn hình định sẵn. Nhưng điều gì xảy ra nếu ta đặt phân phối prior **trực tiếp lên toàn bộ không gian các hàm trơn $$f(x)$$**? Đó chính là phép màu của **Quá trình Gaussian (Gaussian Process — GP)**: một mô hình Bayes phi tham số có khả năng uốn lượn linh hoạt theo dữ liệu và tự động mở rộng dải bất định ở những vùng chưa có quan sát.

---
### Video ngắn: Quá trình Gaussian & Ảnh hưởng của Length-Scale ℓ

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/gp-kernel-posterior.mp4"></video>
</div>

Video dài khoảng 41 giây (có thuyết minh tiếng Việt): thêm từng điểm dữ liệu làm thắt chặt dải bất định 95% của GP và trượt độ dài tương quan ℓ trong kernel RBF từ 0.45 đến 2.60.

---


## Mục tiêu học tập

- Hiểu định nghĩa Quá trình Gaussian như phân phối chuẩn đa biến mở rộng sang vô hạn chiều.
- Phân biệt vai trò của các **hàm nhân hiệp phương sai (kernels)**: RBF (Squared Exponential), Matérn, Periodic, và tác động của độ dài tương quan $$\ell$$ cùng biên độ $$\sigma_f$$.
- Tự tính tay được trung bình và phương sai hậu nghiệm GP tại một điểm dự báo mới $$x_*$$.

## Kiến thức cần nhớ: Hàm Nhân Quyết Định Hình Dạng Hàm Số

- **Định nghĩa GP:** $$f(x) \sim \mathcal{GP}\!\left(m(x),\ k(x, x')\right)$$ nghĩa là với mọi tập hữu hạn điểm $$x_1, \dots, x_n$$, vector giá trị hàm $$(f(x_1), \dots, f(x_n))^T$$ tuân theo phân phối chuẩn đa biến với ma trận hiệp phương sai $$K_{ij} = k(x_i, x_j)$$.
- **Hàm nhân RBF (Squared Exponential):**
  $$k_{\text{RBF}}(x, x') = \sigma_f^2 \exp\!\left(-\frac{(x - x')^2}{2\ell^2}\right).$$
  - $$\ell$$ (*length-scale*): hai điểm cách nhau dưới $$\ell$$ có giá trị hàm tương quan mạnh; $$\ell$$ lớn cho hàm rất mượt, $$\ell$$ nhỏ cho hàm dao động nhanh.
  - $$\sigma_f$$ (*output scale*): quyết định biên độ biến thiên theo trục tung.
- **Cập nhật hậu nghiệm dạng đóng:** Với dữ liệu nhiễu $$y = f(X) + \epsilon,\ \epsilon \sim \mathcal{N}(0, \sigma_n^2 I)$$, phân phối hậu nghiệm tại điểm mới $$X_*$$ vẫn là phân phối chuẩn:
  $$\boldsymbol{\mu}_* = K_* (K + \sigma_n^2 I)^{-1} \mathbf{y}, \qquad \mathbf{\Sigma}_* = K_{**} - K_* (K + \sigma_n^2 I)^{-1} K_*^T.$$

![Hồi quy Quá trình Gaussian với dải bất định 95%]({{ site.baseurl }}/img/chapter_img/chapter10/gaussian_process_posterior.png)

*Hình 10.1. Quá trình Gaussian với kernel RBF: dải bất định 95% thu hẹp sát tại 5 điểm quan sát và tự động phình rộng ở các khoảng trống.*

## 1. Ví dụ cầm tay chỉ việc: Dự báo tại 1 điểm mới

Giả sử $$m(x) = 0$$, kernel RBF với $$\sigma_f = 1, \ell = 1$$, nhiễu $$\sigma_n = 0$$, và ta quan sát đúng 1 điểm $$x_1 = 0, y_1 = 2.0$$. Hãy dự báo tại $$x_* = 1$$:
- $$K = [k(0, 0)] = [1]$$; $$K_* = [k(1, 0)] = [e^{-0.5}] \approx [0.6065]$$; $$K_{**} = [1]$$.
- Trung bình hậu nghiệm: $$\mu_* = 0.6065 \times 1^{-1} \times 2.0 \approx 1.213$$.
- Phương sai hậu nghiệm: $$\Sigma_* = 1 - 0.6065^2 = 1 - e^{-1} \approx 0.632$$ (giảm so với phương sai prior bằng 1 nhờ thông tin từ $$x_1$$!).

### Thực hành tương tác: Khám phá Kernel & Hậu nghiệm GP

<div style="margin:1.5rem 0;">
<iframe src="{{ site.baseurl }}/public/interactive/gp_kernel_lab.html" style="width:100%;height:560px;border:1px solid #ddd;border-radius:10px;background:#fff;" loading="lazy" title="Gaussian Process Kernel Lab"></iframe>
</div>

---

## Bài tập thực hành

1. **Tính tay với 2 điểm dữ liệu:** Dùng cùng kernel RBF ($$\sigma_f = 1, \ell = 1, \sigma_n = 0$$), tính $$\mu_*$$ và $$\Sigma_*$$ tại $$x_* = 0.5$$ khi có hai quan sát $$(0, 1)$$ và $$(1, 1)$$.
2. **Độ phức tạp tính toán:** Vì sao GP chuẩn tốn $$O(n^3)$$ khi nghịch đảo ma trận $$K + \sigma_n^2 I$$, và khi $$n = 50{,}000$$ ta cần các kỹ thuật xấp xỉ nào (ví dụ: Inducing Points / HSGP)?
3. **Thử nghiệm PyMC:** Dùng `pm.gp.Marginal` với `pm.gp.cov.Matern52` để khớp chuỗi dữ liệu phi tuyến có nhiễu và vẽ 10 đường hàm rút từ hậu nghiệm.
