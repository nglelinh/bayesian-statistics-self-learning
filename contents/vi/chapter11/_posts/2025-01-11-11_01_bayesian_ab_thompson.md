---
layout: post
title: "Bài 11.1: Thử nghiệm A/B Bayes & Thompson Sampling (Multi-Armed Bandits)"
chapter: '11'
order: 1
owner: Nguyen Le Linh
lang: vi
categories:
- chapter11
lesson_type: required
---

Trong thử nghiệm A/B truyền thống (frequentist), bạn phải khóa cố định cỡ mẫu từ đầu, cấm "nhìn trộm" kết quả giữa chừng (nếu không sẽ làm phồng sai lầm loại I), và chịu cảnh chia đều 50% lưu lượng vào phiên bản kém hơn suốt nhiều tuần. **Thử nghiệm A/B Bayes** và thuật toán **Thompson Sampling** giải phóng bạn khỏi cả hai xiềng xích đó: vừa cho biết trực tiếp *xác suất B tốt hơn A* cùng *tổn thất kỳ vọng nếu chọn nhầm*, vừa tự động dồn lưu lượng sang phương án thắng cuộc theo thời gian thực!

---

### Video ngắn: Thompson Sampling trên Multi-Armed Bandit

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/thompson-sampling-bandit.mp4"></video>
</div>

Video minh họa sống động 3 nhánh A, B, C cạnh tranh bằng phân phối Beta: ở mỗi lượt, hệ thống rút mẫu ngẫu nhiên $$\tilde{\theta}_k$$ từ từng đường cong, kéo nhánh có mẫu cao nhất, nhận thưởng/thất bại và lập tức cập nhật hình dạng đường cong hậu nghiệm theo thời gian thực.

---

## Mục tiêu học tập

- Tính trực tiếp **Xác suất thắng** $$P(\theta_B > \theta_A \mid D)$$ và **Tổn thất kỳ vọng (Expected Loss)** trong A/B Testing Bayes.
- Hiểu cơ chế cân bằng **Khám phá – Khai thác (Exploration vs. Exploitation)** cực kỳ thanh lịch của **Thompson Sampling**.
- Cài đặt và chạy thử vòng lặp Thompson Sampling cho bài toán Multi-Armed Bandit nhiều phiên bản.

## Kiến thức cần nhớ: Quyết định A/B và Quy tắc Thompson

- **Mô hình Beta–Binomial cho từng biến thể $$k$$:** Với prior $$\operatorname{Beta}(\alpha_0, \beta_0)$$, sau $$s_k$$ lượt chuyển đổi và $$f_k$$ lượt không chuyển đổi, hậu nghiệm là $$\theta_k \mid D \sim \operatorname{Beta}(\alpha_0 + s_k,\ \beta_0 + f_k)$$.
- **Tiêu chí dừng theo Tổn thất kỳ vọng (Expected Loss):** Nếu ta quyết định chọn B, tổn thất kỳ vọng khi thực ra A tốt hơn B là:
  $$\text{Expected Loss}(B) = \mathbb{E}\!\left[\max(\theta_A - \theta_B,\ 0) \mid D\right].$$
  Khi $$\text{Expected Loss}(B) < \epsilon$$ (ví dụ $$0.001$$ — chấp nhận rủi ro tối đa 0.1% CTR), ta dừng thử nghiệm an toàn mà không sợ lỗi *peeking* như p-value!
- **Thuật toán Thompson Sampling (chỉ 3 dòng):** Ở mỗi lượt người dùng mới đến:
  1. Với mỗi nhánh $$k$$, rút một mẫu $$\tilde{\theta}_k \sim \operatorname{Beta}(\alpha_k, \beta_k)$$.
  2. Chọn nhánh $$k^* = \arg\max_k \tilde{\theta}_k$$ để hiển thị.
  3. Quan sát kết quả $$r \in \{0, 1\}$$ và cập nhật: $$\alpha_{k^*} \leftarrow \alpha_{k^*} + r,\ \beta_{k^*} \leftarrow \beta_{k^*} + (1 - r)$$.

![Phân phối hậu nghiệm Beta của 3 phiên bản sản phẩm trong Thompson Sampling]({{ site.baseurl }}/img/chapter_img/chapter11/thompson_sampling_ab.png)

*Hình 11.1. Ba biến thể A, B, C sau 100 lượt thử mỗi nhánh: Thompson Sampling tự động phân bổ phần lớn lưu lượng tương lai cho biến thể B ($$\text{CTR} \approx 18\%$$) trong khi vẫn dành xác suất nhỏ để kiểm tra A.*

### Thực hành tương tác: Mô phỏng Multi-Armed Bandit với Thompson Sampling

<div style="margin:1.5rem 0;">
<iframe src="{{ site.baseurl }}/public/interactive/thompson_bandit_lab.html" style="width:100%;height:560px;border:1px solid #ddd;border-radius:10px;background:#fff;" loading="lazy" title="Thompson Sampling Bandit Lab"></iframe>
</div>

---

## Bài tập thực hành

1. **Tính xác suất thắng & tổn thất kỳ vọng:** Biết nhánh A có hậu nghiệm $$\operatorname{Beta}(12, 88)$$ và nhánh B có hậu nghiệm $$\operatorname{Beta}(18, 82)$$. Dùng 50.000 mẫu NumPy tính $$P(\theta_B > \theta_A \mid D)$$ và $$\text{Expected Loss}(B)$$.
2. **Tại sao Thompson Sampling tự giảm khám phá theo thời gian?** Giải thích dựa trên độ rộng phương sai của phân phối $$\operatorname{Beta}(\alpha_k, \beta_k)$$ khi số lượt thử $$n_k$$ tăng lớn.
3. **So sánh Regret:** Mô phỏng 1.000 lượt cho 3 nhánh có tỷ lệ thực $$(0.10, 0.18, 0.07)$$; vẽ đường tổng hối tiếc tích lũy (cumulative regret) của A/B Test 50–50 so với Thompson Sampling.
