---
layout: post
title: "Bài 11.3: Mạng Bayes (Bayesian Networks) & Lan truyền Niềm tin"
chapter: '11'
order: 3
owner: Nguyen Le Linh
lang: vi
categories:
- chapter11
lesson_type: required
---

Một hệ thống chẩn đoán y khoa hay phát hiện lỗi phần cứng có 50 biến nhị phân. Bảng phân phối đồng thời đầy đủ cần tới $$2^{50} \approx 10^{15}$$ xác suất — không máy tính nào lưu nổi! **Mạng Bayes (Bayesian Networks)** giải quyết sự bùng nổ tổ hợp này bằng cách biểu diễn các **tính độc lập có điều kiện** trên một **đồ thị có hướng không chu trình (DAG)**, phân rã phân phối khổng lồ thành tích của các bảng xác suất có điều kiện (CPT) nhỏ gọn.

---
### Video ngắn: Mạng Bayes & Hiệu ứng Explaining Away

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/bayesian-network-explaining-away.mp4"></video>
</div>

Video dài khoảng 47 giây (có thuyết minh tiếng Việt): bật bằng chứng Cỏ ướt (W=1) khiến cả Vòi phun và Mưa cùng tăng, rồi bật thêm Mưa (R=1) làm xác suất Vòi phun tụt mạnh từ 43.0% xuống 19.4%.

---


## Mục tiêu học tập

- Viết định lý phân rã phân phối đồng thời của một Mạng Bayes theo tập nút cha $$\operatorname{Pa}(X_i)$$.
- Nhận diện ba cấu trúc cơ bản trong DAG (**Chuỗi — Chain**, **Nhánh rẽ — Fork**, **Hội tụ — Collider**) và hiểu hiện tượng **Giải thích loại trừ (Explaining Away)**.
- Thực hiện tính tay suy luận chính xác (Variable Elimination / Bayes update) trên mạng kinh điển *Mây – Vòi phun – Mưa – Cỏ ướt*.

## Kiến thức cần nhớ: Phân rã Mạng Bayes và Explaining Away

- **Phân rã phân phối đồng thời:** Với DAG gồm các biến $$X_1, \dots, X_n$$:
  $$P(X_1, \dots, X_n) = \prod_{i=1}^{n} P\!\left(X_i \mid \operatorname{Pa}(X_i)\right).$$
- **Mạng Cỏ ướt (Sprinkler Network):**
  $$P(C, S, R, W) = P(C)\,P(S \mid C)\,P(R \mid C)\,P(W \mid S, R).$$
  Thay vì cần $$2^4 - 1 = 15$$ tham số tự do, mạng chỉ cần $$1 + 2 + 2 + 4 = 9$$ tham số!
- **Hiện tượng Explaining Away (tại nút Collider $$S \to W \leftarrow R$$):** Khi chưa nhìn thấy cỏ ướt ($$W$$ chưa biết), vòi phun $$S$$ và trời mưa $$R$$ độc lập có điều kiện khi biết trời mây $$C$$. Nhưng ngay khi quan sát thấy **cỏ ướt ($$W = 1$$)**, nếu biết thêm **trời mưa ($$R = 1$$)** thì xác suất vòi phun đã bật $$P(S = 1 \mid W = 1, R = 1)$$ lập tức **giảm mạnh** — vì trời mưa đã "giải thích thay" nguyên nhân làm ướt cỏ!

![Mạng Bayes kinh điển Mây - Vòi phun - Mưa - Cỏ ướt]({{ site.baseurl }}/img/chapter_img/chapter11/bayesian_network_dag.png)

*Hình 11.3. Đồ thị Mạng Bayes 4 nút minh họa phân rã xác suất và hiện tượng "explaining away" khi quan sát nút hội tụ Wet Grass.*

## 1. Ví dụ cầm tay chỉ việc: Suy luận ngược trong Mạng Cỏ ướt

Giả sử $$P(C=1)=0.5$$; $$P(S=1 \mid C=1)=0.1,\ P(S=1 \mid C=0)=0.5$$; $$P(R=1 \mid C=1)=0.8,\ P(R=1 \mid C=0)=0.2$$; và $$P(W=1 \mid S, R)$$ bằng $$0.99$$ khi cả hai bật, $$0.90$$ khi chỉ một trong hai bật, và $$0.00$$ khi cả hai tắt.
Khi quan sát thấy cỏ ướt ($$W=1$$):
- Tính tổng xác suất $$P(W=1) = \sum_{c,s,r} P(c)P(s\mid c)P(r\mid c)P(W=1\mid s,r) \approx 0.6471$$.
- Xác suất trời mưa là $$P(R=1 \mid W=1) \approx 70.8\%$$ và xác suất vòi phun bật là $$P(S=1 \mid W=1) \approx 43.0\%$$.
- Nếu bước ra cửa thấy **trời đang mưa ($$R=1$$)**, xác suất vòi phun bật lập tức tụt từ $$43.0\%$$ xuống chỉ còn $$P(S=1 \mid W=1, R=1) \approx 19.4\%$$!

### Thực hành tương tác: Bật/tắt Bằng chứng & Quan sát Explaining Away

<div style="margin:1.5rem 0;">
<iframe src="{{ site.baseurl }}/public/interactive/bayesian_network_lab.html" style="width:100%;height:560px;border:1px solid #ddd;border-radius:10px;background:#fff;" loading="lazy" title="Bayesian Network Interactive Lab"></iframe>
</div>

---

## Bài tập thực hành

1. **Đếm số tham số tiết kiệm được:** Một Mạng Bayes dạng chuỗi $$X_1 \to X_2 \to \dots \to X_{10}$$ gồm 10 biến nhị phân cần bao nhiêu tham số độc lập so với phân phối đồng thời đầy đủ ($$2^{10} - 1$$)?
2. **Kiểm tra d-separation:** Trong mạng Hình 11.3, $$S$$ và $$R$$ có độc lập có điều kiện khi chỉ biết $$C$$ không? Còn khi biết cả $$C$$ và $$W$$ thì sao?
3. **Lập trình suy luận chính xác:** Viết hàm Python tính $$P(R=1 \mid W=1, S=1)$$ cho bảng CPT ở ví dụ trên và so sánh với $$P(R=1 \mid W=1)$$.
