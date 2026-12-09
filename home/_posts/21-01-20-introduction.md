---
layout: post
title: introduction
order: 1
chapter: home
---

# Tự học Thống kê Bayes: Tư duy Xác suất như một Ngôn ngữ Mô hình hóa

Thống kê cổ điển thường trả lời câu hỏi *"Nếu giả thuyết không đúng, dữ liệu này hiếm cỡ nào?"* qua một con số p-value đơn lẻ. **Thống kê Bayes** đi theo con đường ngược lại và tự nhiên hơn cho khoa học dữ liệu: **coi mô hình là một cỗ máy sinh dữ liệu có thể tham số hóa**, mã hóa tri thức ban đầu thành phân phối *tiên nghiệm (prior)*, rồi cập nhật liên tục thành phân phối *hậu nghiệm (posterior)* ngay khi quan sát thêm dữ liệu mới.

Khóa học gồm **13 chương (85 bài giảng tiếng Việt và 88 bài tiếng Anh)** cùng **128 video ngắn**, lấy cảm hứng từ giáo trình *Statistical Rethinking* của Richard McElreath và thực hành tính toán xác suất hiện đại bằng **Python, PyMC và ArviZ**.

<div class="content-box insight-box textbook-block" markdown="1">

**Bốn trụ cột của tư duy Bayes trong khóa học:**

1. **Nền tảng xác suất & phê phán p-value (Chương 00–02):** Xác suất có điều kiện, định lý Bayes, phân biệt *xác suất* với *hàm hợp lý (likelihood)*, và vai trò của prior như cơ chế phòng chống quá khớp (*overfitting*).
2. **Tính toán hậu nghiệm & MCMC (Chương 03–04):** Khi tích phân chuẩn hóa không có dạng đóng, ta đi từ xấp xỉ lưới, xấp xỉ Laplace đến **Markov Chain Monte Carlo (MCMC)** và Hamiltonian Monte Carlo (HMC/NUTS).
3. **Mô hình hóa nhân quả, GLM & Mô hình phân cấp (Chương 05–09):** Đồ thị nhân quả (DAG) tránh bẫy nhiễu (*confounding*), hồi quy logistic/Poisson, tiêu chuẩn thông tin **WAIC / PSIS-LOO**, và sức mạnh chia sẻ thông tin (*partial pooling*) trong mô hình đa tầng.
4. **Học máy Bayes & Thực hành (Chương 10–12):** Quá trình Gaussian (Gaussian Processes), mô hình hỗn hợp, bộ lọc Kalman, Thompson Sampling, Tối ưu hóa Bayes, Mạng Bayes và 8 bài Lab Python hoàn chỉnh.

</div>

## Cách học hiệu quả

1. **Nếu cần củng cố xác suất và giải tích nền:** Bắt đầu từ [Chương 00]({{ site.baseurl }}/contents/vi/chapter00/) (22 bài nền tảng về xác suất, phân phối, ước lượng hợp lý cực đại, đại số tuyến tính và luật số lớn). Nếu đã vững, có thể vào thẳng [Chương 01]({{ site.baseurl }}/contents/vi/chapter01/).
2. **Thử nghiệm trực tiếp trên mô phỏng:** Thay đổi tham số prior và cỡ mẫu trong mã Python/PyMC để quan sát đường cong posterior dịch chuyển và thu hẹp độ bất định như thế nào.
3. **Thực hành đầy đủ Chương 12:** Làm trọn bộ 8 bài Lab tổng hợp từ quy tắc Bayes cơ bản đến phân tích dữ liệu thực tế.
