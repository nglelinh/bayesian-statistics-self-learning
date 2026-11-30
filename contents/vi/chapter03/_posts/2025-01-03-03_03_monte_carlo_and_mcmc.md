---
layout: post
title: "Bài 3.3: Monte Carlo, Metropolis–Hastings & Gibbs Sampling"
chapter: '03'
order: 3
owner: Nguyen Le Linh
lang: vi
categories:
- chapter03
lesson_type: required
---

Trong một mô hình Bayes có 20 tham số, xấp xỉ lưới đòi hỏi số điểm nhiều hơn số nguyên tử trong vũ trụ, còn xấp xỉ Laplace lại thất bại khi hậu nghiệm lệch hoặc hình phễu. Làm sao lấy mẫu chính xác từ $$p(\theta \mid y) = \frac{p(y \mid \theta) p(\theta)}{p(y)}$$ khi ta **thậm chí không tính được hằng số chuẩn hóa $$p(y)$$** ở mẫu số? Câu trả lời làm thay đổi toàn bộ khoa học dữ liệu thế kỷ 20–21 là **Markov Chain Monte Carlo (MCMC)**.

---
### Video ngắn: Metropolis–Hastings: bước nhảy chấp nhận/từ chối

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/metropolis-random-walk.mp4"></video>
</div>

Video dài khoảng 26 giây (có thuyết minh tiếng Việt): minh họa từng bước đề xuất, tỷ số chấp nhận r triệt tiêu mẫu số p(y), chấp nhận/từ chối và quá trình mẫu tụ về đỉnh Beta(7, 4).

---


## Mục tiêu học tập

- Hiểu tại sao tỷ số hậu nghiệm $$\frac{p(\theta^* \mid y)}{p(\theta^{(t)} \mid y)}$$ triệt tiêu hoàn toàn hằng số chuẩn hóa $$p(y)$$.
- Nắm vững quy tắc đề xuất và chấp nhận của thuật toán **Metropolis–Hastings** (theo Blitzstein & Hwang và Kruschke).
- Hiểu **Gibbs Sampling** như trường hợp đặc biệt của Metropolis–Hastings với tỷ lệ chấp nhận 100% khi biết phân phối điều kiện đầy đủ.

## Kiến thức cần nhớ: Chuỗi Markov và Cân bằng chi tiết

- **Ý tưởng cốt lõi:** Thay vì rút các mẫu độc lập, MCMC xây dựng một bước đi ngẫu nhiên (chuỗi Markov $$\theta^{(0)}, \theta^{(1)}, \theta^{(2)}, \dots$$) sao cho **phân phối dừng (stationary distribution)** của chuỗi trùng đúng với hậu nghiệm $$p(\theta \mid y)$$.
- **Điều kiện cân bằng chi tiết (Detailed Balance):** Nếu xác suất chuyển trạng thái $$T(\theta \to \theta')$$ thỏa mãn
  $$\pi(\theta)\,T(\theta \to \theta') = \pi(\theta')\,T(\theta' \to \theta)$$
  thì $$\pi(\theta) = p(\theta \mid y)$$ chắc chắn là phân phối dừng của chuỗi.
- **Triệt tiêu hằng số chuẩn hóa:** Vì quy tắc chấp nhận chỉ dùng tỷ số $$\frac{\tilde{p}(\theta^*)}{\tilde{p}(\theta^{(t)})}$$ với $$\tilde{p}(\theta) = p(y \mid \theta) p(\theta)$$, ta không bao giờ phải tính tích phân mẫu số $$p(y)$$!

## 1. Thuật toán Metropolis–Hastings

Bắt đầu từ trạng thái hiện tại $$\theta^{(t)}$$:

1. **Đề xuất (Propose):** Rút ứng viên $$\theta^* \sim q(\theta^* \mid \theta^{(t)})$$ (ví dụ: bước nhảy Gaussian $$\theta^* = \theta^{(t)} + \epsilon,\ \epsilon \sim \mathcal{N}(0, \sigma_{\text{step}}^2)$$).
2. **Tính xác suất chấp nhận:**
   $$\alpha(\theta^{(t)}, \theta^*) = \min\!\left(1,\ \frac{\tilde{p}(\theta^*)\, q(\theta^{(t)} \mid \theta^*)}{\tilde{p}(\theta^{(t)})\, q(\theta^* \mid \theta^{(t)})}\right).$$
   Nếu phân phối đề xuất đối xứng ($$q(\theta^{(t)} \mid \theta^*) = q(\theta^* \mid \theta^{(t)})$$), tỷ số $$q$$ triệt tiêu — ta thu được **thuật toán Metropolis** kinh điển.
3. **Quyết định:** Rút $$u \sim \operatorname{Uniform}(0, 1)$$. Nếu $$u < \alpha$$ thì nhận $$\theta^{(t+1)} = \theta^*$$; ngược lại giữ nguyên $$\theta^{(t+1)} = \theta^{(t)}$$.

### Ví dụ cầm tay chỉ việc: 3 bước Metropolis trên $$\operatorname{Beta}(7, 4)$$

Với mật độ chưa chuẩn hóa $$\tilde{p}(\theta) = \theta^6 (1-\theta)^3$$ trên $$(0, 1)$$, giả sử chuỗi bắt đầu ở $$\theta^{(0)} = 0.40$$ ($$\tilde{p}(0.40) = 0.4^6 \cdot 0.6^3 \approx 8.85 \times 10^{-4}$$):

- **Bước 1:** Đề xuất $$\theta^* = 0.60$$ ($$\tilde{p}(0.60) = 0.6^6 \cdot 0.4^3 \approx 2.99 \times 10^{-3}$$). Tỷ số $$r = 2.99/0.885 \approx 3.37 > 1 \implies \alpha = 1$$. **Chấp nhận chắc chắn**, chuyển sang $$\theta^{(1)} = 0.60$$.
- **Bước 2:** Đề xuất $$\theta^* = 0.85$$ ($$\tilde{p}(0.85) \approx 1.27 \times 10^{-3}$$). Tỷ số $$r = 1.27/2.99 \approx 0.425$$. Rút $$u = 0.62 > 0.425 \implies$$ **Từ chối**, giữ nguyên $$\theta^{(2)} = 0.60$$.
- **Bước 3:** Đề xuất $$\theta^* = 0.70$$ ($$\tilde{p}(0.70) \approx 3.18 \times 10^{-3}$$). Tỷ số $$r \approx 1.06 > 1 \implies \alpha = 1$$. **Chấp nhận**, chuyển sang $$\theta^{(3)} = 0.70$$.

![Quỹ đạo và phân phối mẫu Metropolis-Hastings cho Beta(7,4)]({{ site.baseurl }}/img/chapter_img/chapter03/mh_trace_hist.png)

*Hình 3.3. Chuỗi Metropolis đi lang thang qua không gian tham số (trái); sau khi bỏ đoạn burn-in, biểu đồ tần suất khớp chặt với phân phối $$\operatorname{Beta}(7, 4)$$ thực sự (phải).*

## 2. Gibbs Sampling: Cập nhật luân phiên theo tọa độ

Khi có nhiều tham số $$(\theta_1, \theta_2, \dots, \theta_d)$$ và ta biết dạng giải tích của từng **phân phối điều kiện đầy đủ** $$p(\theta_j \mid \theta_{-j}, y)$$, **Gibbs Sampling** lần lượt rút:
$$\theta_1^{(t+1)} \sim p(\theta_1 \mid \theta_2^{(t)}, \dots, \theta_d^{(t)}, y), \qquad \theta_2^{(t+1)} \sim p(\theta_2 \mid \theta_1^{(t+1)}, \dots, \theta_d^{(t)}, y), \dots$$

Như Kruschke chỉ ra, Gibbs Sampling chính là một trường hợp đặc biệt của Metropolis–Hastings trong đó đề xuất trùng khít với phân phối điều kiện đầy đủ nên xác suất chấp nhận luôn bằng **100%**. Tuy nhiên, khi các tham số tương quan mạnh (hậu nghiệm dạng hẻm núi chéo hẹp), cả Random-Walk Metropolis lẫn Gibbs đều đi zíc-zắc cực chậm — mở đường cho HMC/NUTS ở bài 3.4.

### Tương tác: Chạy thử Metropolis, Gibbs và HMC

<div data-demo="mcmc-explainer" data-lang="vi"></div>
<script src="{{ '/public/js/explainers/bayes-explainer.js' | relative_url }}"></script>

---

## Bài tập thực hành

1. **Ảnh hưởng của bước nhảy $$\sigma_{\text{step}}$$:** Viết vòng lặp Metropolis 5.000 bước cho $$\operatorname{Beta}(7, 4)$$ với ba giá trị $$\sigma_{\text{step}} \in \{0.01,\ 0.25,\ 2.0\}$$. So sánh tỷ lệ chấp nhận và hình dạng trace plot.
2. **Chứng minh cân bằng chi tiết:** Kiểm tra trực tiếp rằng với xác suất chấp nhận $$\alpha(x, y) = \min\!\left(1, \frac{\pi(y) q(x \mid y)}{\pi(x) q(y \mid x)}\right)$$, đẳng thức $$\pi(x) q(y \mid x) \alpha(x, y) = \pi(y) q(x \mid y) \alpha(y, x)$$ luôn đúng với mọi $$x \neq y$$.
3. **Gibbs cho chuẩn 2 chiều:** Biết $$(X, Y) \sim \mathcal{N}\!\left(\mathbf{0}, \begin{pmatrix} 1 & \rho \\ \rho & 1 \end{pmatrix}\right)$$ với $$\rho = 0.95$$. Viết Gibbs sampler dùng $$X \mid Y=y \sim \mathcal{N}(\rho y, 1-\rho^2)$$ và quan sát hiện tượng tự tương quan cao khi $$\rho \to 1$$.
