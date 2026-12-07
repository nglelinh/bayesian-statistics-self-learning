---
layout: post
title: contents
chapter: home
order: 1
owner: Nguyen Le Linh
---

# Thống kê Bayes tự học

Khóa tự học thống kê Bayes bằng tiếng Việt, dựa trên giáo trình *Statistical Rethinking* của Richard McElreath. Ở đây thống kê là việc xây một mô hình xác suất cho dữ liệu, rồi cập nhật mô hình khi có thêm dữ liệu, thay vì chỉ nhìn vào p-value. Các ví dụ được tính bằng Python với PyMC và ArviZ.

## Mục tiêu

- Viết được mô hình Bayes cho một bài toán thực tế: chọn likelihood, chọn prior và giải thích posterior.
- Lấy mẫu posterior bằng xấp xỉ lưới, xấp xỉ Laplace và MCMC, và kiểm tra được chuỗi MCMC đã hội tụ hay chưa.
- Dùng hồi quy tuyến tính, GLM và mô hình phân cấp cho dữ liệu thật.
- Đọc DAG để nhận ra biến gây nhiễu trước khi kết luận về nhân quả.
- So sánh mô hình bằng posterior predictive check, WAIC và LOO.

## Các chương

- **Chương 0.** [Kiến thức cơ bản]({{ site.baseurl }}/contents/vi/chapter00/): xác suất, các phân phối thường gặp, thống kê mô tả, Python, đại số tuyến tính và giải tích cần dùng.
- **Chương 1.** [Suy luận Bayes và phê phán p-value]({{ site.baseurl }}/contents/vi/chapter01/): khủng hoảng tái lập, xác suất như độ hợp lý, định lý Bayes, so sánh cách nhìn Bayes và tần suất.
- **Chương 2.** [Xác suất, likelihood và cập nhật Bayes]({{ site.baseurl }}/contents/vi/chapter02/): phân phối, likelihood, prior, posterior, prior liên hợp, xấp xỉ lưới.
- **Chương 3.** [Lấy mẫu hậu nghiệm và MCMC]({{ site.baseurl }}/contents/vi/chapter03/): khoảng đáng tin, xấp xỉ Laplace, Metropolis–Hastings, Gibbs.
- **Chương 4.** [Hồi quy tuyến tính Bayes]({{ site.baseurl }}/contents/vi/chapter04/): mô hình sinh dữ liệu, chọn prior cho hồi quy, cơ sở toán học của MCMC.
- **Chương 5.** [Hồi quy đa biến và tư duy nhân quả]({{ site.baseurl }}/contents/vi/chapter05/): nhiều biến dự báo, DAG, biến gây nhiễu, đa cộng tuyến.
- **Chương 6.** [Mô hình tuyến tính tổng quát (GLM)]({{ site.baseurl }}/contents/vi/chapter06/): hồi quy logistic, hồi quy Poisson, đánh giá GLM.
- **Chương 7.** [Prior, chính quy hóa và quá khớp]({{ site.baseurl }}/contents/vi/chapter07/): prior đóng vai trò chính quy hóa, đánh đổi bias–variance, chọn biến.
- **Chương 8.** [Kiểm tra và so sánh mô hình]({{ site.baseurl }}/contents/vi/chapter08/): posterior predictive check, WAIC, LOO.
- **Chương 9.** [Mô hình phân cấp]({{ site.baseurl }}/contents/vi/chapter09/): gộp một phần và hiệu ứng co, hệ số chặn và hệ số góc biến thiên, prior LKJ.
- **Chương 10.** [Mô hình Bayes nâng cao]({{ site.baseurl }}/contents/vi/chapter10/): quá trình Gauss, mô hình hỗn hợp, chuỗi thời gian và bộ lọc Kalman.
- **Chương 11.** [Ứng dụng Bayes hiện đại]({{ site.baseurl }}/contents/vi/chapter11/): A/B test Bayes và Thompson sampling, tối ưu hóa Bayes, mạng Bayes.
- **Chương 12.** [Labs thực hành]({{ site.baseurl }}/contents/vi/chapter12/): các bài lab làm trên máy, từ quy tắc Bayes đến mô hình đầy đủ.

## Tài liệu

- Richard McElreath, *Statistical Rethinking: A Bayesian Course with Examples in R and Stan*, 2nd ed., CRC Press, 2020. Giáo trình chính.
- Andrew Gelman và cộng sự, *Bayesian Data Analysis*, 3rd ed., CRC Press, 2013.
- John K. Kruschke, *Doing Bayesian Data Analysis*, 2nd ed., Academic Press, 2014.

*English: a self-study course in Bayesian statistics based on McElreath's Statistical Rethinking, with examples in Python (PyMC, ArviZ). Lessons come in Vietnamese and English; use the flags at the top of the page to switch language.*
