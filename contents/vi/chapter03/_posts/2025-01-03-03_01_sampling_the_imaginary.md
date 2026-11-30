---
layout: post
title: "Bài 3.1: Lấy mẫu từ Hậu nghiệm & Khoảng đáng tin (HDI vs. ETI)"
chapter: '03'
order: 1
owner: Nguyen Le Linh
lang: vi
categories:
- chapter03
lesson_type: required
---

Một bác sĩ nói với bạn rằng xét nghiệm dương tính có xác suất mắc bệnh thực sự là 0.16, nhưng bệnh nhân lại rất khó hình dung "0.16" là lớn hay nhỏ. Nếu đổi sang ngôn ngữ tần suất tự nhiên — *trong 1.000 người có kết quả dương tính, chỉ khoảng 160 người thực sự mắc bệnh* — mọi người lập tức hiểu ra. Đó chính là triết lý **Lấy mẫu từ Hậu nghiệm (Sampling the Imaginary)** của Richard McElreath: thay vì vật lộn với các tích phân giải tích phức tạp trên phân phối hậu nghiệm $$p(\theta \mid y)$$, ta rút hàng nghìn mẫu $$\theta^{(1)}, \dots, \theta^{(S)}$$ từ hậu nghiệm và biến mọi câu hỏi xác suất thành **phép đếm đơn giản**.

---
### Video ngắn: Lấy mẫu hậu nghiệm: HDI vs. ETI trên phân phối lệch

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/sampling-hdi-eti.mp4"></video>
</div>

Video dài khoảng 38 giây (có thuyết minh tiếng Việt): rút mẫu từ phân phối lệch Beta(2, 10), so sánh khoảng 95% ETI cắt đều 2 đuôi với khoảng 95% HDI hẹp nhất bằng đường ngưỡng mật độ trượt trực tiếp.

---


## Mục tiêu học tập

- Biến đổi các bài toán tích phân hậu nghiệm (xác suất khoảng, kỳ vọng hàm phi tuyến, dự báo hậu nghiệm) thành phép đếm trên tập mẫu.
- Phân biệt rạch ròi **Khoảng mật độ cao nhất (HDI / HPDI)** với **Khoảng hai đuôi đều nhau (ETI / Percentile Interval)** trên phân phối lệch.
- Hiểu cách chọn ước lượng điểm tối ưu (mean, median, MAP) gắn với từng hàm mất mát (loss function).

## Kiến thức cần nhớ: Từ Tích phân sang Phép đếm

- **Tích phân Monte Carlo cơ bản:** Với mọi hàm $$g(\theta)$$, kỳ vọng hậu nghiệm $$\mathbb{E}[g(\theta) \mid y] = \int g(\theta) p(\theta \mid y)\,d\theta \approx \frac{1}{S}\sum_{s=1}^S g(\theta^{(s)})$$.
- **Xác suất hậu nghiệm của một mệnh đề:** $$P(\theta > c \mid y) \approx \frac{1}{S}\sum_{s=1}^S \mathbb{I}(\theta^{(s)} > c)$$. Không cần tra bảng hay tính tích phân tay.
- **Tóm tắt bất định (Credible Intervals):** Khác với khoảng tin cậy tần suất (confidence interval), khoảng đáng tin 95% (credible interval) cho phép phát biểu trực tiếp: *với dữ liệu đã quan sát và mô hình đã chọn, xác suất tham số nằm trong khoảng này là 95%*.

## 1. HDI và ETI: Khi nào hai khoảng này khác nhau?

Xét phân phối hậu nghiệm lệch phải $$\theta \mid y \sim \operatorname{Beta}(2, 10)$$ (ví dụ: quan sát 1 ca thành công trong 10 thử nghiệm với prior đều $$\operatorname{Beta}(1, 1)$$).

![So sánh 95% ETI và 95% HDI trên phân phối lệch Beta(2,10)]({{ site.baseurl }}/img/chapter_img/chapter03/hdi_vs_eti.png)

*Hình 3.1. Trên phân phối lệch phải $$\operatorname{Beta}(2, 10)$$, khoảng ETI cắt đều 2.5% mỗi đuôi nên dài hơn và bỏ sót vùng mật độ cao gần 0, trong khi 95% HDI là khoảng hẹp nhất chứa đúng các giá trị khả dĩ nhất.*

- **Equal-Tailed Interval (ETI 95%):** Lấy phân vị thứ 2.5% và 97.5%. Với $$\operatorname{Beta}(2, 10)$$, ETI 95% là $$[0.023,\ 0.413]$$ (độ rộng $$0.390$$).
- **Highest Density Interval (HDI 95%):** Là khoảng **ngắn nhất** chứa 95% khối lượng xác suất, sao cho mọi điểm bên trong đều có mật độ cao hơn mọi điểm bên ngoài (Kruschke, *Doing Bayesian Data Analysis*). Với $$\operatorname{Beta}(2, 10)$$, HDI 95% là $$[0.005,\ 0.365]$$ (độ rộng $$0.360$$), bao gồm cả đỉnh mode tại $$\theta = 1/10 = 0.10$$ và dịch sát về phía vùng mật độ cao.

### Ví dụ cầm tay chỉ việc: Tóm tắt mẫu hậu nghiệm bằng Python

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(42)
samples = rng.beta(2, 10, size=20_000)

# 1. Câu hỏi xác suất trực tiếp bằng phép đếm
p_below_20 = np.mean(samples < 0.20)          # ~ 0.678
# 2. ETI 95%
eti_95 = np.quantile(samples, [0.025, 0.975])
# 3. HDI 95% (thuật toán cửa sổ trượt ngắn nhất trên mẫu đã sắp xếp)
s_sorted = np.sort(samples)
m = int(np.ceil(0.95 * len(s_sorted)))
widths = s_sorted[m:] - s_sorted[:-m]
i_min = np.argmin(widths)
hdi_95 = (s_sorted[i_min], s_sorted[i_min + m])
print(f"P(theta < 0.20) = {p_below_20:.3f}, ETI = {eti_95.round(3)}, HDI = ({hdi_95[0]:.3f}, {hdi_95[1]:.3f})")
```

## 2. Hàm mất mát và Ước lượng điểm

Nếu buộc phải chọn một con số duy nhất $$\hat{\theta}$$ thay vì cả phân phối hậu nghiệm, ta phải chỉ rõ **hàm mất mát** $$L(\theta, \hat{\theta})$$:

| Hàm mất mát | Biểu thức $$L(\theta, \hat{\theta})$$ | Ước lượng điểm tối ưu Bayes |
|---|---|---|
| Sai số bình phương | $$(\theta - \hat{\theta})^2$$ | **Posterior Mean** $$\mathbb{E}[\theta \mid y]$$ |
| Sai số tuyệt đối | $$\vert \theta - \hat{\theta} \vert$$ | **Posterior Median** |
| Mất mát 0–1 | $$\mathbb{I}(\theta \neq \hat{\theta})$$ | **MAP (Posterior Mode)** |

### Tương tác: So sánh khoảng tin cậy và khoảng đáng tin

<div data-demo="interval-explainer" data-lang="vi"></div>
<script src="{{ '/public/js/explainers/bayes-explainer.js' | relative_url }}"></script>

## 3. Dự báo Hậu nghiệm (Posterior Predictive Sampling)

Từ tập mẫu $$\theta^{(s)}$$, ta dễ dàng tạo **phân phối dự báo hậu nghiệm** cho dữ liệu mới $$\tilde{y}$$ mà không cần giải tích phân $$\int p(\tilde{y} \mid \theta) p(\theta \mid y)\,d\theta$$: chỉ cần với mỗi $$\theta^{(s)}$$, sinh $$\tilde{y}^{(s)} \sim p(\tilde{y} \mid \theta^{(s)})$$. Bằng cách này, dự báo tự động mang theo **cả hai nguồn bất định**: bất định về tham số $$\theta$$ và bất định ngẫu nhiên của chính quá trình quan sát.

---

## Bài tập thực hành

1. **Tính tay và kiểm chứng bằng mẫu:** Cho hậu nghiệm $$\theta \mid y \sim \operatorname{Beta}(1, 5)$$. Hãy tính giải tích xác suất $$P(\theta < 0.3 \mid y)$$, sau đó rút $$10^4$$ mẫu bằng NumPy để đối chiếu sai số Monte Carlo.
2. **HDI vs. ETI:** Với hậu nghiệm $$\operatorname{Beta}(1, 5)$$, hãy giải thích tại sao đầu dưới của 95% HDI đúng bằng $$0$$ trong khi đầu dưới của 95% ETI lớn hơn $$0$$.
3. **Hàm mất mát bất đối xứng:** Giả sử dự đoán cao hơn thực tế tốn phạt gấp 3 lần dự đoán thấp hơn thực tế: $$L(\theta, \hat{\theta}) = 3(\hat{\theta} - \theta)$$ nếu $$\hat{\theta} > \theta$$ và $$(\theta - \hat{\theta})$$ nếu $$\hat{\theta} \le \theta$$. Dùng tập mẫu hậu nghiệm để tìm $$\hat{\theta}$$ tối ưu bằng tìm kiếm số.
