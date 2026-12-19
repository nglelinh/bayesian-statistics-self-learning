---
layout: post
title: contents
chapter: home
order: 2
---

## Tổng quan 13 chương (85 bài học)

Khóa học bao quát từ xác suất nền tảng, MCMC, mô hình hồi quy và suy luận nhân quả đến mô hình phân cấp và học máy Bayes.

---

## Phần I. Nền tảng, Quy tắc Bayes và Lấy mẫu MCMC (Chương 00–03)

### [Chương 00: Kiến thức cơ bản]({{ site.baseurl }}/contents/vi/chapter00/) (22 bài)
Xác suất, biến ngẫu nhiên, các phân phối rời rạc và liên tục kinh điển, phân phối đồng thời, định lý giới hạn trung tâm, ước lượng hợp lý cực đại (MLE) và kiểm định giả định mô hình.

### [Chương 01: Suy luận Bayes và Phê phán p-values]({{ site.baseurl }}/contents/vi/chapter01/) (6 bài)
Khủng hoảng tái lập trong khoa học, hiểu xác suất như mức độ hợp lý (*plausibility*), định lý Bayes, mô phỏng "khu vườn dữ liệu" và quy trình cập nhật niềm tin.

### [Chương 02: Xác suất, Likelihood và Cập nhật Bayes]({{ site.baseurl }}/contents/vi/chapter02/) (7 bài)
Phân biệt xác suất và hàm hợp lý, chọn prior thông tin vs yếu, họ phân phối liên hợp (*conjugate priors*), và bài học từ dữ liệu ít đến dữ liệu lớn.

### [Chương 03: Lấy mẫu Hậu nghiệm và Từ Xấp xỉ đến MCMC]({{ site.baseurl }}/contents/vi/chapter03/) (4 bài)
Tại sao phương pháp lưới thất bại ở số chiều lớn; xấp xỉ toàn phương (Laplace), thuật toán Metropolis–Hastings, Gibbs và Hamiltonian Monte Carlo (HMC).

---

## Phần II. Hồi quy, Nhân quả và Kiểm định Mô hình (Chương 04–08)

### [Chương 04: Hồi quy tuyến tính Bayes]({{ site.baseurl }}/contents/vi/chapter04/) (8 bài)
Mô hình hóa sinh dữ liệu cho hồi quy tuyến tính, dự đoán hậu nghiệm có dải bất định (*posterior predictive*), chọn prior có nguyên tắc và lý thuyết toán học của MCMC.

### [Chương 05: Hồi quy đa biến và Tư duy nhân quả]({{ site.baseurl }}/contents/vi/chapter05/) (5 bài)
Hồi quy nhiều biến, **đồ thị nhân quả DAG**, phân biệt biến nhiễu (*confounder*), biến trung gian và biến va chạm (*collider*), hiện tượng đa cộng tuyến.

### [Chương 06: Mô hình tuyến tính tổng quát Bayes (GLM)]({{ site.baseurl }}/contents/vi/chapter06/) (4 bài)
Hàm liên kết (*link function*), hồi quy logistic cho dữ liệu nhị phân, hồi quy Poisson cho dữ liệu đếm và đánh giá mô hình GLM.

### [Chương 07: Priors, Regularization và Overfitting]({{ site.baseurl }}/contents/vi/chapter07/) (4 bài)
Chính quy hóa bằng phân phối tiên nghiệm (liên hệ Ridge/Lasso với prior chuẩn và Laplace), đánh đổi sai số chệch–phương sai (*bias–variance tradeoff*).

### [Chương 08: Kiểm tra và So sánh mô hình]({{ site.baseurl }}/contents/vi/chapter08/) (5 bài)
Kiểm tra dự đoán hậu nghiệm (*Posterior Predictive Checks*), tiêu chuẩn thông tin **WAIC** và **PSIS-LOO**, chiến lược so sánh và kết hợp nhiều mô hình.

---

## Phần III. Mô hình Phân cấp, Nâng cao và Thực hành Labs (Chương 09–12)

### [Chương 09: Mô hình phân cấp và đa tầng (Hierarchical Models)]({{ site.baseurl }}/contents/vi/chapter09/) (4 bài)
Hiệu ứng co cụm (*partial pooling & shrinkage*), hệ số chặn biến thiên, hệ số góc biến thiên và phân phối tiên nghiệm LKJ cho ma trận tương quan.

### [Chương 10: Mô hình Bayes nâng cao]({{ site.baseurl }}/contents/vi/chapter10/) (4 bài)
**Quá trình Gaussian (Gaussian Processes)** với hàm nhân, mô hình hỗn hợp Bayes (*mixture models*), chuỗi thời gian không gian trạng thái và bộ lọc Kalman.

### [Chương 11: Thực chiến và Ứng dụng Bayes hiện đại]({{ site.baseurl }}/contents/vi/chapter11/) (4 bài)
Thử nghiệm A/B theo Bayes và thuật toán Thompson Sampling, **Tối ưu hóa Bayes (Bayesian Optimization)** cho tinh chỉnh siêu tham số, và Mạng Bayes.

### [Chương 12: Labs thực hành Bayesian]({{ site.baseurl }}/vi/chapter12/) (8 bài)
Tám bài thực hành mã Python từng bước: từ cập nhật Bayes cơ bản, hồi quy đa biến đến mô hình phân cấp và chẩn đoán hội tụ chuỗi MCMC.

---

## Giáo trình & Tài liệu tham khảo

- Richard McElreath, *Statistical Rethinking: A Bayesian Course with Examples in R and Stan*, 2nd ed., CRC Press.
- Andrew Gelman et al., *Bayesian Data Analysis (BDA3)*, 3rd ed., CRC Press.
- Osvaldo Martin, *Bayesian Analysis with Python*, Packt.
- Kevin P. Murphy, *Probabilistic Machine Learning: An Introduction*, MIT Press.

---

*English summary: **Bayesian Statistics Self-Learning** contains **85 Vietnamese and 88 English lessons** across Chapters 00–12, inspired by McElreath's Statistical Rethinking and powered by Python, PyMC, and ArviZ. Topics span probability foundations, MCMC/HMC, causal DAGs, GLMs, WAIC/PSIS-LOO, hierarchical partial pooling, Gaussian processes, Bayesian optimization, and 8 hands-on labs. Start with [Chapter 00 (English)]({{ site.baseurl }}/contents/en/chapter00/) or switch language from any lesson.*
