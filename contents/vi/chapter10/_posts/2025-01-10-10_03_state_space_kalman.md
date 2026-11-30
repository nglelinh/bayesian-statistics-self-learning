---
layout: post
title: "Bài 10.3: Chuỗi thời gian Bayes, Không gian trạng thái & Bộ lọc Kalman"
chapter: '10'
order: 3
owner: Nguyen Le Linh
lang: vi
categories:
- chapter10
lesson_type: required
---

Một chiếc tàu vũ trụ Apollo bay tới Mặt Trăng hay một xe tự lái chạy trong đường hầm liên tục nhận tín hiệu cảm biến nhiễu loạn. Làm thế nào hệ thống kết hợp **định luật vật lý dự đoán chuyển động** với **số đo cảm biến có sai số** theo từng mili-giây để ước lượng vị trí chính xác nhất? Câu trả lời kinh điển — **Bộ lọc Kalman (Kalman Filter)** — thực chất chính là **cập nhật Bayes tuần tự (Sequential Bayesian Updating)** trong mô hình không gian trạng thái tuyến tính Gaussian!

---

### Video ngắn: Bộ lọc Kalman qua mô phỏng vật lý chuyển động thực

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/kalman-filter-tracking.mp4"></video>
</div>

Video mô phỏng vật thể di chuyển có quán tính dưới tín hiệu radar nhiễu: vòng bất định prior giãn rộng khi dự đoán theo động học, rồi co chặt lại thành hậu nghiệm ngay khi phép đo mới xuất hiện cùng quỹ đạo `TracedPath` và chỉ số Kalman Gain theo thời gian thực.

---

## Mục tiêu học tập

- Mô hình hóa chuỗi thời gian bằng **Mô hình Không gian Trạng thái (State-Space Model)**: phương trình chuyển trạng thái và phương trình quan sát.
- Hiểu hai bước lặp **Dự đoán (Predict)** và **Cập nhật (Update)** của Bộ lọc Kalman như một vòng lặp Bayes chuẩn–chuẩn liên hợp.
- Diễn giải trực giác **Hệ số khuếch đại Kalman (Kalman Gain $$K_t$$)** như trọng số cân bằng giữa độ tin cậy của mô hình vật lý và độ tin cậy của cảm biến.

## Kiến thức cần nhớ: Vòng lặp Dự đoán – Cập nhật 1 Chiều

Xét trạng thái ẩn $$x_t$$ (vị trí thực) và phép đo nhiễu $$y_t$$:
- **Phương trình trạng thái:** $$x_t = x_{t-1} + v\,\Delta t + w_t, \quad w_t \sim \mathcal{N}(0, Q)$$ ($$Q$$: nhiễu quá trình).
- **Phương trình quan sát:** $$y_t = x_t + \nu_t, \quad \nu_t \sim \mathcal{N}(0, R)$$ ($$R$$: nhiễu cảm biến).

Tại mỗi bước thời gian $$t$$, xuất phát từ hậu nghiệm bước trước $$x_{t-1} \mid y_{1:t-1} \sim \mathcal{N}(m_{t-1}, P_{t-1})$$:
1. **Bước Dự đoán (Prior ở thời điểm $$t$$):**
   $$m_t^- = m_{t-1} + v\,\Delta t, \qquad P_t^- = P_{t-1} + Q.$$
   *(Độ bất định luôn tăng thêm $$Q$$ vì thế giới thực có nhiễu động lực.)*
2. **Bước Cập nhật (Posterior khi nhận đo lường $$y_t$$):**
   $$K_t = \frac{P_t^-}{P_t^- + R}, \qquad m_t = m_t^- + K_t (y_t - m_t^-), \qquad P_t = (1 - K_t) P_t^-.$$

![Bộ lọc Kalman 1D bám theo quỹ đạo thực từ số đo nhiễu]({{ site.baseurl }}/img/chapter_img/chapter10/kalman_filter_tracking.png)

*Hình 10.3. Quỹ đạo thực (đen), số đo cảm biến nhiễu mạnh (chấm đỏ) và ước lượng hậu nghiệm của Bộ lọc Kalman (xanh) kèm dải bất định 95%.*

## 1. Ví dụ cầm tay chỉ việc: 1 bước Bộ lọc Kalman

Giả sử ước lượng trước là $$m_0 = 10.0,\ P_0 = 4.0$$, vận tốc $$v\,\Delta t = 2.0$$, nhiễu quá trình $$Q = 1.0$$, nhiễu cảm biến $$R = 5.0$$, và cảm biến đo được $$y_1 = 15.0$$:
- **Dự đoán:** $$m_1^- = 10.0 + 2.0 = 12.0$$, $$P_1^- = 4.0 + 1.0 = 5.0$$.
- **Kalman Gain:** $$K_1 = \frac{5.0}{5.0 + 5.0} = 0.50$$ (vì bất định dự đoán và nhiễu cảm biến bằng nhau!).
- **Cập nhật:** $$m_1 = 12.0 + 0.50(15.0 - 12.0) = 13.5$$, và phương sai hậu nghiệm giảm một nửa còn $$P_1 = (1 - 0.50)\times 5.0 = 2.5$$!

### Thực hành tương tác: Mô phỏng Bộ lọc Kalman theo thời gian thực

<div style="margin:1.5rem 0;">
<iframe src="{{ site.baseurl }}/public/interactive/kalman_filter_lab.html" style="width:100%;height:560px;border:1px solid #ddd;border-radius:10px;background:#fff;" loading="lazy" title="Kalman Filter Interactive Lab"></iframe>
</div>

---

## Bài tập thực hành

1. **Tính tay bước thứ 2:** Tiếp nối ví dụ trên ($$m_1 = 13.5, P_1 = 2.5$$), nếu ở bước $$t = 2$$ cảm biến đo được $$y_2 = 14.0$$ (giữ nguyên $$v\Delta t = 2, Q = 1, R = 5$$), hãy tính $$m_2^-, P_2^-, K_2, m_2, P_2$$.
2. **Hai trường hợp giới hạn của $$K_t$$:** Điều gì xảy ra với $$K_t$$ và $$m_t$$ khi cảm biến gần như hoàn hảo ($$R \to 0$$) so với khi cảm biến cực kỳ nhiễu ($$R \to \infty$$)?
3. **Mất tín hiệu GPS:** Trong thực tế khi xe đi vào hầm và không có phép đo $$y_t$$ trong 5 giây liên tiếp, công thức Bộ lọc Kalman xử lý thế nào và phương sai $$P_t$$ thay đổi ra sao?
