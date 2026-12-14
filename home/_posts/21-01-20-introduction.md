---
layout: post
title: introduction
order: 1
chapter: home
---

# Thống kê Bayes: Tư duy Xác suất như một Ngôn ngữ Mô hình hóa và Suy luận Nhân quả

Khi một bác sĩ nhận kết quả xét nghiệm dương tính đối với một căn bệnh hiếm gặp, hay khi một nhóm kỹ sư đánh giá độ an toàn của thuật toán mới chỉ sau vài chục lần thử nghiệm thực địa, câu hỏi quyết định mà con người thực sự cần trả lời không phải là *"Giả sử không có bệnh/không có hiệu ứng, xác suất xuất hiện dữ liệu cực đoan như thế này là bao nhiêu?"* ($$p$$-value của thống kê tần suất cổ điển). Câu hỏi tự nhiên và trực diện hơn nhiều là: **"Sau khi quan sát bằng chứng dữ liệu này, bản thân giả thuyết hay tham số $$\theta$$ đang nằm ở vùng nào với độ tin cậy bao nhiêu?"**

**Thống kê Bayes (Bayesian Statistics)** trả lời thẳng vào câu hỏi đó. Thay vì xem tham số chưa biết là một hằng số cố định rồi chỉ trả ra một ước lượng điểm đơn độc, tư duy Bayes dùng chính ngôn ngữ xác suất để biểu diễn mọi mức độ bất định: mỗi mô hình được thiết kế minh bạch như **một cỗ máy sinh dữ liệu có cấu trúc nhân quả**, khởi đầu từ tri thức nền hợp lý ban đầu (*phân phối tiên nghiệm — Prior*) và cập nhật liên tục thành bức tranh nhận thức mới (*phân phối hậu nghiệm — Posterior*) mỗi khi có thêm dữ liệu.

<div class="content-box insight-box textbook-block" markdown="1">

**Tư tưởng hạt nhân xuyên suốt 13 chương.** Mọi mô hình trong khóa học — từ ước lượng tỷ lệ đơn giản, hồi quy đa tầng cho tới quá trình Gaussian vô hạn chiều — đều vận hành trên một động cơ toán học duy nhất là **Định lý Bayes dạng phân phối**:

$$p(\theta \mid \mathcal{D}) = \frac{p(\mathcal{D} \mid \theta)\,p(\theta)}{p(\mathcal{D})} = \frac{p(\mathcal{D} \mid \theta)\,p(\theta)}{\int_{\Theta} p(\mathcal{D} \mid \theta')\,p(\theta')\,d\theta'}$$

*Hiểu trực quan:* Suy luận khoa học theo Bayes là sự thỏa hiệp định lượng có kỷ luật giữa hai nguồn thông tin: **Tiên nghiệm $$p(\theta)$$** đóng vai trò "bộ lọc điều chuẩn" ngăn mô hình chạy theo nhiễu khi mẫu ít, còn **Hàm hợp lý $$p(\mathcal{D} \mid \theta)$$** chấm điểm xem giá trị tham số nào giải thích dữ liệu thực tế khớp nhất. Khi không gian tham số $$\Theta$$ có hàng trăm hay hàng nghìn chiều khiến tích phân chuẩn hóa ở mẫu số không thể tính bằng công thức đóng, thuật toán **Hamiltonian Monte Carlo (HMC)** sẽ đóng vai một hạt vật lý lướt dọc địa hình hậu nghiệm để vẽ lại chính xác hình dáng của $$p(\theta \mid \mathcal{D})$$.

</div>

<figure class="textbook-figure" style="margin: 1.6rem 0; text-align: center;">
  <img src="{{ site.baseurl }}/img/home/intro_concept.svg" alt="Cập nhật phân phối Tiên nghiệm và Hàm hợp lý thành Hậu nghiệm kèm vùng HDI 94% và quỹ đạo lấy mẫu Hamiltonian Monte Carlo" style="max-width: 100%; height: auto; display: block; margin: 0 auto;">
  <figcaption style="margin-top: 0.6rem; font-size: 0.92rem; color: #475569; font-style: italic;">
    Cơ chế phần chính của Thống kê Bayes hiện đại: (Trái) Nhân phân phối Tiên nghiệm \(p(\theta)\) với Hàm hợp lý \(p(\mathcal{D}\mid\theta)\) tạo ra phân phối Hậu nghiệm \(p(\theta\mid\mathcal{D})\) sắc nét hơn cùng khoảng mật độ cao nhất (94% HDI); (Phải) Trên không gian nhiều tham số tương quan \((\theta_1, \theta_2)\), thuật toán Hamiltonian Monte Carlo (HMC / NUTS) mượn động lực học vật lý để lấy mẫu mượt mà không bị kẹt như bước đi ngẫu nhiên cổ điển.
  </figcaption>
</figure>

## Bốn phần chính nhận thức xuyên suốt 13 chương

Lấy cảm hứng từ lối dẫn dắt sâu sắc của giáo trình *Statistical Rethinking* (Richard McElreath) kết hợp thực hành lập trình xác suất hiện đại bằng **Python, PyMC và ArviZ**, khóa học gồm **13 chương (85 bài giảng tiếng Việt và 88 bài tiếng Anh)** cùng **128 video ngắn** và công cụ tương tác [DAG Explorer]({{ site.baseurl }}/tools/dag-explorer-page/):

1. **Chặng I · Chương 00–02 — Nền tảng Xác suất và Cơ chế Cập nhật Bayes (35 bài VI):** Hệ thống hóa trọn vẹn móng toán học tại Chương 00 (22 bài về phân phối xác suất, giải tích, đại số ma trận, MLE); phân tích cuộc khủng hoảng tái lập khoa học của $$p$$-value, phân biệt rạch ròi *xác suất* với *likelihood* và xây dựng mô hình cập nhật Bayes đầu tiên.
2. **Chặng II · Chương 03–04 — Thuật toán Lấy mẫu MCMC và Hồi quy Tuyến tính Sinh dữ liệu (12 bài VI):** Đi từ xấp xỉ lưới, xấp xỉ bậc hai Laplace đến bản chất của **Markov Chain Monte Carlo (Metropolis–Hastings, HMC / NUTS)**, chẩn đoán hội tụ chuỗi ($$\hat{R}$$, ESS) và xây dựng hồi quy tuyến tính Bayes kèm dự báo hậu nghiệm.
3. **Chặng III · Chương 05–09 — Suy luận Nhân quả (DAG), GLM và Mô hình Phân cấp Đa tầng (22 bài VI):** Dùng **Đồ thị nhân quả có hướng không chu trình (DAG)** để tránh bẫy biến nhiễu, biến va chạm (*collider bias*) và nghịch lý Simpson; mở rộng sang Mô hình tuyến tính tổng quát (Logistic, Poisson), tiên nghiệm chính quy hóa chống quá khớp, so sánh mô hình bằng **WAIC / PSIS-LOO** và sức mạnh chia sẻ thông tin (*partial pooling / shrinkage*) của **Mô hình phân cấp (Hierarchical Models)**.
4. **Chặng IV · Chương 10–12 — Học máy Xác suất Nâng cao và 8 Bài Lab Thực chiến (16 bài VI):** Quá trình Gaussian (*Gaussian Processes*), mô hình hỗn hợp biến ẩn, bộ lọc Kalman chuỗi thời gian, ra quyết định tối ưu dưới bất định với **Thompson Sampling & Tối ưu hóa Bayes (Bayesian Optimization)**, Mạng Bayes và trọn bộ **8 bài Lab Python/PyMC** giải quyết dữ liệu thực tế từ đầu đến cuối.

## Điều kiện đầu vào và lộ trình học cá nhân hóa

**Kiến thức cần biết trước:** Biết lập trình Python cơ bản và nắm sơ lược về đạo hàm, tích phân, vector – ma trận. Ngay cả khi bạn đã quên nhiều kiến thức xác suất đại cương, **[Chương 00: Kiến thức Cơ bản]({{ site.baseurl }}/contents/vi/chapter00/)** (22 bài được thiết kế riêng như một khóa đệm hoàn chỉnh) sẽ giúp bạn tự tin bắt nhịp từ đầu.

| Đối tượng người học | Lộ trình đề xuất | Trọng tâm chính cần nắm vững |
|---|---|---|
| **Người mới bắt đầu hoặc muốn xây lại gốc Xác suất** | Học từ **[Chương 00]({{ site.baseurl }}/contents/vi/chapter00/)** $$\rightarrow$$ tuần tự **Chương 01–09** $$\rightarrow$$ chọn làm Lab Chương 12 | Phân phối cơ bản, cập nhật prior $$\rightarrow$$ posterior, MCMC/PyMC, hồi quy Bayes và mô hình phân cấp |
| **Nhà Khoa học Dữ liệu, Kinh tế, Y sinh & Nghiên cứu Nhân quả** | Vào thẳng **Chương 01–09** (kết hợp công cụ *DAG Explorer*) $$\rightarrow$$ **Chương 12** | Phê phán $$p$$-value, đồ thị nhân quả DAG, GLM đếm/nhị phân, kiểm tra dự báo hậu nghiệm (PPC), WAIC/LOO và *partial pooling* |
| **Kỹ sư Học máy, AI & Hệ thống Quyết định Tự động** | Chương 02–04 $$\rightarrow$$ Chương 07–09 $$\rightarrow$$ **Chương 10–12** | HMC/NUTS chiều cao, tiên nghiệm thưa, Gaussian Processes, bộ lọc Kalman, Thompson Sampling và Bayesian Optimization |

## Vị trí trên Bản đồ Toán học và Kết nối Liên ngành

<figure class="textbook-figure" style="margin: 1.6rem 0; text-align: center;">
  <img src="{{ site.baseurl }}/img/home/intro_math_map.svg" alt="Bản đồ nhận thức Thống kê Bayes và giao lộ sang Lý thuyết quyết định, Động lực học Hamilton, Đồ thị nhân quả và Không gian Hilbert RKHS" style="max-width: 100%; height: auto; display: block; margin: 0 auto;">
  <figcaption style="margin-top: 0.6rem; font-size: 0.92rem; color: #475569; font-style: italic;">
    Thống kê Bayes hiện đại là cuộc hội ngộ tuyệt đẹp giữa Lý thuyết xác suất, Động lực học Hamilton trên đa tạp symplectic, Lý thuyết đồ thị nhân quả, Giải tích hàm và Tối ưu hóa biến phân.
  </figcaption>
</figure>

### Mở rộng sang các ngành Toán học hiện đại
- **Lý thuyết quyết định thống kê (*Statistical Decision Theory*):** Khi gắn phân phối hậu nghiệm với một hàm tổn thất $$L(\theta, a)$$, quy tắc quyết định Bayes luôn cực tiểu hóa rủi ro kỳ vọng; sâu sắc hơn, **Định lý lớp hoàn chỉnh của Abraham Wald** chứng minh rằng mọi thủ tục thống kê "chấp nhận được" (*admissible* — không bị thủ tục nào khác tốt hơn ở mọi trường hợp) đều bản chất là một ước lượng Bayes hoặc giới hạn của ước lượng Bayes.
- **Hệ động lực Hamilton, Hình học Symplectic và Lý thuyết Ergodic:** Đây là liên kết đáng kinh ngạc nhất giữa vật lý toán và thống kê tính toán: thuật toán HMC/NUTS ở Chương 03–04 biến log-mật độ hậu nghiệm $$-\log p(\theta \mid \mathcal{D})$$ thành *thế năng trọng trường*, bổ sung biến động lượng giả và tích phân phương trình vi phân Hamilton bảo toàn thể tích không gian pha (Định lý Liouville), kết hợp định lý ergodic của xích Markov để lấy mẫu chính xác trên không gian hàng vạn chiều.
- **Phép tính biến phân và Hình học thông tin (*Variational Inference & Information Geometry*):** Khi dữ liệu lên tới hàng chục triệu điểm, *Suy luận biến phân* đổi bài toán tính tích phân Bayes sang bài toán tối ưu phiếm hàm: tìm phân phối xấp xỉ $$q^*(\theta)$$ gần hậu nghiệm thật nhất theo phân kỳ Kullback–Leibler $$D_{\mathrm{KL}}(q \parallel p)$$ trên đa tạp Riemann của các phân phối xác suất.
- **Giải tích hàm trên Không gian Hilbert nhân tái tạo (*Gaussian Processes & RKHS*):** Ở Chương 10, Quá trình Gaussian nâng tiên nghiệm Bayes từ vector tham số hữu hạn chiều lên **không gian hàm vô hạn chiều** thông qua hàm nhân hiệp phương sai nửa xác định dương (Định lý Mercer).

### Liên thông trực tiếp trong hệ sinh thái khóa học
- **[Xác suất và Thống kê tính toán](https://nglelinh.github.io/probability-and-statistics-self-learning/):** Đối chiếu trực tiếp hai trường phái Tần suất (*Frequentist*) và *Bayesian* — giúp bạn hiểu rõ khi nào MLE trùng với ước lượng MAP (tiên nghiệm đều), và khi nào tiên nghiệm chính quy hóa vượt trội hoàn toàn trên mẫu nhỏ hoặc mô hình phân cấp.
- **[Giải tích 1 và 2](https://nglelinh.github.io/calculus-self-learning/) & [Đại số tuyến tính](https://nglelinh.github.io/linear-algebra-self-learning/):** Cung cấp tích phân nhiều chiều, định thức Jacobian khi đổi biến tham số (như biến đổi log/logit để HMC chạy trên $$\mathbb{R}^d$$ không bị chặn) và phân rã Cholesky cho ma trận hiệp phương sai của Quá trình Gaussian.
- **[Tối ưu hóa](https://nglelinh.github.io/optimization-for-data-science-self-learning/) & [Học sâu](https://nglelinh.github.io/deep-learning-self-learning/):** Nối sang xấp xỉ Laplace (dùng Hessian tại cực đại MAP), Vi phân tự động (*AutoDiff* bên dưới PyMC/JAX để tính gradient cho HMC) và Tối ưu hóa Bayes cho siêu tham số mô hình học sâu.

---

*English Overview: **Bayesian Statistics Self-Learning** is a full bilingual course (**13 chapters: 85 Vietnamese and 88 English lessons**, plus **128 short videos** and an interactive **DAG Explorer**), inspired by McElreath's *Statistical Rethinking* and powered by **Python, PyMC, and ArviZ**. It covers probability foundations, Bayesian updating, MCMC/HMC sampling, causal DAGs, GLMs, WAIC/PSIS-LOO model comparison, hierarchical partial pooling, Gaussian Processes, Bayesian Optimization, and 8 end-to-end Python Labs. Switch languages on any page or start at [Chapter 01 (EN)]({{ site.baseurl }}/contents/en/chapter01/).*
