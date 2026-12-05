---
layout: post
title: "Bài 1.1: Khủng hoảng Khoa học và Giới hạn của P-values"
chapter: '01'
order: 1
owner: Nguyen Le Linh
lang: vi
categories:
- chapter01
lesson_type: required
---

Năm 2015, dự án *Open Science Collaboration* công bố kết quả gây chấn động cộng đồng khoa học trên tạp chí *Science*: khi 270 nhà nghiên cứu lặp lại cẩn thận 100 thí nghiệm tâm lý học từng đăng trên các tạp chí hàng đầu, chưa đầy 40% tái lập được kết quả có ý nghĩa thống kê. Trước đó một thập kỷ, John Ioannidis đã cảnh báo trong bài báo nổi tiếng *"Why Most Published Research Findings Are False"* (2005) rằng sự kết hợp giữa ngưỡng cứng $$p < 0.05$$, mẫu nhỏ và thiên lệch công bố đang sản sinh hàng loạt phát hiện giả.

Bài học này mở đầu Chương 1 bằng cách mổ xẻ đúng căn nguyên toán học của cuộc khủng hoảng đó — không phải để bài bác công cụ tần suất một cách cảm tính, mà để thấy rõ câu hỏi cốt lõi nào mà $$p$$-value vốn không được thiết kế để trả lời.

---

## Mục tiêu học tập

Sau bài này, bạn cần nắm được ba nội dung chính. Thứ nhất, vì sao nhiều nghiên cứu đã công bố lại không thể tái lập kết quả. Thứ hai, vì sao p-value thường bị hiểu sai và dễ bị lạm dụng. Thứ ba, vì sao những vấn đề đó thúc đẩy cộng đồng khoa học tìm đến các phương pháp suy luận khác, trong đó có thống kê Bayes.

> **Ví dụ mini.** Một nghiên cứu báo cáo p-value < 0.05 cho thấy thuốc mới có hiệu quả, nhưng khi nhóm nghiên cứu khác lặp lại đúng thiết kế thí nghiệm thì không còn quan sát thấy hiệu quả đó nữa. Đây là dạng tình huống điển hình dẫn đến khủng hoảng tái lập.
>
> **Câu hỏi tự kiểm tra.** Một p-value nhỏ có thực sự đồng nghĩa với việc giả thuyết nghiên cứu là đúng không?

## Kiến thức cần nhớ: Kiểm định giả thuyết, Dương tính giả và Khủng hoảng tái lập

Để hiểu sâu cơ chế toán học đứng sau khủng hoảng tái lập, cần liên kết ba trụ cột:

- **Kiểm định giả thuyết không (NHST & p-value):** $$p$$-value là xác suất có điều kiện $$P(\text{dữ liệu cực đoan như thế này hoặc hơn} \mid H_0)$$. Nó giả định trước rằng giả thuyết không $$H_0$$ đúng, hoàn toàn không phải xác suất $$P(H_0 \mid \text{dữ liệu})$$.
- **Lực kiểm định và Tỷ lệ nền (Power & Base Rate):** Xác suất một kết quả có $$p < 0.05$$ thực sự là phát hiện thật phụ thuộc mạnh vào hai yếu tố thường bị bỏ quên: tỷ lệ giả thuyết thật trong lĩnh vực đó (prior $$P(H_1)$$) và lực kiểm định ($$1 - \beta$$).
- **Cầu nối sang Thống kê Bayes:** Thống kê Bayes đặt trực tiếp câu hỏi mà nhà khoa học thực sự muốn biết — $$P(H_1 \mid \text{dữ liệu})$$ và phân phối hậu nghiệm của độ lớn hiệu ứng — đồng thời miễn nhiễm với lỗi dừng thu thập tùy ý (*optional stopping*) nhờ nguyên lý hợp lý (*likelihood principle*).

---

## 1. Khủng hoảng tái lập là gì?

Trong khoa học, một kết quả đáng tin cậy không chỉ cần có số liệu “đẹp” trên một bài báo, mà còn phải **lặp lại được** khi nhóm nghiên cứu khác tiến hành lại thí nghiệm theo quy trình tương tự. Tuy nhiên, trong nhiều lĩnh vực như tâm lý học, y học tiền lâm sàng hay khoa học xã hội, không ít kết quả nổi bật đã không thể tái lập.

![Thống kê khủng hoảng tái lập]({{ site.baseurl }}/img/chapter_img/chapter01/replication_crisis_stats.png)

Điều này không có nghĩa là phần lớn các nhà khoa học đều gian lận. Nguyên nhân chủ yếu nằm ở việc dữ liệu thường chứa nhiều nhiễu, cỡ mẫu hay bị giới hạn, trong khi hệ thống công bố lại ưu ái mạnh mẽ những kết quả đạt nhãn “có ý nghĩa thống kê”.

## 2. Cơ chế phía sau khủng hoảng tái lập

Hãy tưởng tượng 20 nhóm nghiên cứu độc lập cùng kiểm tra một giả thuyết mà thực chất là sai. Nếu mỗi nhóm sử dụng ngưỡng $$p < 0.05$$, thì chỉ riêng do biến động ngẫu nhiên, ta vẫn kỳ vọng có khoảng 1 nhóm thu được “kết quả có ý nghĩa thống kê”. Nếu đúng nhóm thu được kết quả “đẹp” ấy được đăng báo còn 19 nhóm còn lại không công bố, thì kho tài liệu khoa học sẽ trông như thể giả thuyết đó đã được củng cố. Đây là một trong những cơ chế đáng lo ngại nhất đằng sau khủng hoảng tái lập.

### Video ngắn: 20 Phòng Lab & Ngăn kéo Hồ sơ (File Drawer Problem)

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:8px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/ch01-01a-file-drawer-phacking.mp4"></video>
</div>

Video dài khoảng 19 giây (mô phỏng chuyển động liên tục, sẽ bổ sung thuyết minh): mô phỏng 20 phòng lab kiểm định một giả thuyết hoàn toàn sai với α = 0.05: 19 kết quả âm tính bị giấu vào ngăn kéo, chỉ 1 dương tính giả (p = 0.031) được đăng báo.

## 3. P-value thực chất là gì?

Định nghĩa chuẩn của p-value như sau:

> **P-value là xác suất quan sát được dữ liệu cực đoan ngang bằng hoặc hơn dữ liệu đang có, với giả định giả thuyết không $$H_0$$ là đúng.**

Nói gọn hơn, p-value trả lời câu hỏi: **nếu giả thuyết không $$H_0$$ là đúng, thì dữ liệu quan sát được có bất thường không?**

Ví dụ, nếu $$H_0$$ phát biểu rằng thuốc không có hiệu quả, còn dữ liệu cho thấy nhóm dùng thuốc cải thiện nhiều hơn nhóm đối chứng, thì một p-value nhỏ chỉ có nghĩa là dữ liệu này khá bất thường nếu giả thuyết không thực sự đúng. Vấn đề nảy sinh ở chỗ đó **không phải** câu hỏi mà nhà nghiên cứu thực sự muốn trả lời. Nhà nghiên cứu thường muốn biết giả thuyết có khả năng đúng đến đâu, bằng chứng mạnh mức nào, hiệu ứng lớn hay nhỏ, và kết quả đáng tin tới đâu — những câu hỏi mà p-value không trả lời trực tiếp.

## 4. Cách đọc p-value cho đúng

Giả sử một thử nghiệm cho $$p = 0.03$$. Con số này **không** có nghĩa là “xác suất giả thuyết không đúng là 3%”, và cũng không có nghĩa là “xác suất thuốc có hiệu quả là 97%”. Nó chỉ có nghĩa là nếu thuốc thực sự không có hiệu quả, thì xác suất quan sát được dữ liệu này hoặc cực đoan hơn chỉ vào khoảng 3%. Sự khác biệt nghe có vẻ tinh tế, nhưng thực chất là một khoảng cách lớn về mặt logic.

## 5. Những hiểu lầm phổ biến nhất về p-value

Dưới đây là những hiểu lầm rất thường gặp, kể cả trong các bài báo khoa học.

### Hiểu lầm 1. P-value là xác suất giả thuyết không đúng

Sai. P-value là:

$$
P(\text{dữ liệu hoặc cực đoan hơn} \mid H_0),
$$

không phải:

$$
P(H_0 \mid \text{dữ liệu}).
$$

### Hiểu lầm 2. P-value nhỏ nghĩa là hiệu ứng lớn

Sai. P-value phụ thuộc mạnh vào cỡ mẫu: khi cỡ mẫu rất lớn, một hiệu ứng rất nhỏ vẫn có thể tạo ra p-value nhỏ; ngược lại, khi cỡ mẫu nhỏ, một hiệu ứng tương đối lớn vẫn có thể chưa đủ để vượt qua ngưỡng 0.05.

#### Video ngắn: Bẫy Cỡ mẫu Khổng lồ: Hiệu ứng tí hon nhưng vẫn ra p < 0.05!

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:8px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/ch01-01c-pvalue-sample-size-trap.mp4"></video>
</div>

Video dài khoảng 23 giây (mô phỏng chuyển động liên tục, sẽ bổ sung thuyết minh): trượt cỡ mẫu n từ 50 → 12.000 cho một hiệu ứng rất nhỏ (+1%): đường cong chuẩn co hẹp dần kéo p-value từ 0.89 xuống 0.028 dù tác động thực tế không đổi.

### Hiểu lầm 3. P-value > 0.05 nghĩa là không có hiệu ứng

Sai. Kết quả này có thể chỉ phản ánh rằng dữ liệu hiện có chưa đủ mạnh để phát hiện hiệu ứng.

### Hiểu lầm 4. 0.049 và 0.051 khác nhau về bản chất

Thực tế hai giá trị này gần như không khác nhau. Tuy nhiên, khi biến ngưỡng 0.05 thành một ranh giới đỗ/trượt cứng nhắc, người ta thường diễn giải chúng như hai kết quả đối lập hoàn toàn.

## 6. Vì sao p-value dễ bị lạm dụng?

Khi hệ thống công bố chỉ ưu tiên kết quả “có ý nghĩa thống kê”, người nghiên cứu dễ bị cuốn vào những thao tác linh hoạt quá mức như thử nhiều biến đầu ra khác nhau, thử nhiều cách lọc dữ liệu, loại bỏ ngoại lai (outlier) có chọn lọc, dừng thu thập dữ liệu ngay khi vừa chạm ngưỡng, hoặc chỉ báo cáo phân tích cho kết quả đẹp nhất. Những hành vi này không phải lúc nào cũng xuất phát từ ý định gian lận; nhiều khi chúng bắt nguồn từ áp lực công bố và tâm lý cho rằng mình chỉ đang “khám phá dữ liệu”. Tuy vậy, hậu quả vẫn giống nhau: tỷ lệ phát hiện giả (false positive) tăng mạnh.

## 7. Dừng thu thập tùy ý (Optional stopping): một ví dụ dễ gặp

Giả sử bạn bắt đầu với 20 người tham gia và chưa thấy p-value đủ nhỏ. Bạn tuyển thêm 10 người, rồi thêm 10 người nữa, cho đến khi $$p < 0.05$$ thì dừng lại. Thao tác này nghe có vẻ vô hại, nhưng nó âm thầm làm tăng xác suất thu được “kết quả có ý nghĩa thống kê” hoàn toàn do ngẫu nhiên. Trong thống kê Bayes, việc cập nhật tuần tự diễn ra tự nhiên hơn nhiều, còn trong kiểm định tần suất cổ điển, việc quyết định dừng dựa trên dữ liệu đang quan sát sẽ phá vỡ ý nghĩa ban đầu của p-value.

### 7.1. Một ví dụ bằng con số: nhìn dữ liệu cho tới khi p < 0.05

Giả sử một nghiên cứu bắt đầu với 20 người tham gia và thu được $$p=0.18$$. Chưa hài lòng, người nghiên cứu tuyển thêm 10 người và thấy $$p=0.09$$. Vẫn chưa đạt ngưỡng, họ tuyển thêm 10 người nữa, thấy $$p=0.047$$, liền dừng ngay và công bố kết quả có ý nghĩa thống kê.

Vấn đề không nằm ở riêng con số $$0.047$$, mà ở chỗ quy tắc dừng đã phụ thuộc vào chính dữ liệu đang quan sát. Nếu kế hoạch ban đầu là thu đủ 60 người rồi mới kiểm định, p-value cuối cùng hoàn toàn có thể quay lại một mức như $$0.11$$. Do đó, optional stopping làm tăng cơ hội “vừa kịp” chạm ngưỡng, ngay cả khi hiệu ứng thực rất yếu hoặc không tồn tại.

### Video ngắn: Bẫy Dừng Thu thập Tùy ý (Optional Stopping)

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:8px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/ch01-01b-optional-stopping-trap.mp4"></video>
</div>

Video dài khoảng 21 giây (mô phỏng chuyển động liên tục, sẽ bổ sung thuyết minh): quỹ đạo p-value của một đồng xu 100% cân bằng chạm ngưỡng p < 0.05 do ngẫu nhiên rồi bật ngược trở lại, giải thích vì sao nhìn dữ liệu liên tục đẩy dương tính giả lên trên 25%.

## 8. Thiên lệch công bố (Publication bias): điều làm méo bức tranh khoa học

Ngay cả khi từng nghiên cứu riêng lẻ đều được thực hiện đúng quy trình, bức tranh khoa học vẫn có thể bị sai lệch nếu các kết quả “dương tính” được công bố còn các kết quả “âm tính” bị xếp lại trong ngăn kéo. Khi đó, người đọc chỉ nhìn thấy các nghiên cứu “thành công” và dễ đánh giá quá cao độ mạnh của bằng chứng dành cho một giả thuyết. Đây là lý do ta không nên đánh giá một phát hiện khoa học chỉ dựa trên một bài báo đơn lẻ.

## 9. Ví dụ nổi tiếng: ngoại cảm và những tuyên bố phi thường

Một ví dụ thường được nhắc đến là các nghiên cứu tuyên bố tìm thấy bằng chứng về ngoại cảm. Nếu chỉ nhìn vào p-value, một vài kết quả có vẻ “đáng chú ý”. Tuy nhiên, trực giác khoa học cho thấy một tuyên bố càng phi thường thì càng đòi hỏi bằng chứng mạnh hơn rất nhiều.

P-value không phân biệt được một giả thuyết quen thuộc như “aspirin giúp giảm đau đầu” với một tuyên bố phi thường như “con người nhìn thấy tương lai”; nó chỉ đo mức độ bất thường của dữ liệu dưới giả thuyết không. Phân tích Bayes khác ở chỗ cho phép đưa **mức độ hợp lý ban đầu (prior plausibility)** vào mô hình: một giả thuyết khó tin ngay từ đầu sẽ cần bằng chứng mạnh hơn nhiều để xác suất hậu nghiệm trở nên thuyết phục.

![Cách nhìn Frequentist: p-value đo độ lạ của dữ liệu]({{ site.baseurl }}/img/chapter_img/chapter01/chapter01_pvalue_vs_posterior_frequentist.png)

![Cách nhìn Bayesian: posterior nói trực tiếp về xác suất điều ta quan tâm]({{ site.baseurl }}/img/chapter_img/chapter01/chapter01_pvalue_vs_posterior_bayesian.png)

### Video ngắn: Thí nghiệm Ngoại cảm (Bem, 2011): Cùng p = 0.01 nhưng Hai Kết luận!

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:8px;background:#0e0e10;" src="{{ site.baseurl }}/public/videos/reels/ch01-01d-extraordinary-claims-esp.mp4"></video>
</div>

Video dài khoảng 16 giây (mô phỏng chuyển động liên tục, sẽ bổ sung thuyết minh): áp cùng một bằng chứng (Bayes Factor ×10) cho thuốc cải tiến (Prior 50% → 90.9%) và năng lực ngoại cảm ESP (Prior 0.1% → chỉ 0.99%).

## 10. Vấn đề cốt lõi: p-value trả lời sai câu hỏi

Đây là điểm quan trọng nhất của bài học. Nhà khoa học thường muốn biết giả thuyết nào đáng tin hơn, tham số có thể nằm trong khoảng nào, dữ liệu ủng hộ giả thuyết mạnh đến mức nào, và độ bất định còn lại là bao nhiêu. Trong khi đó, p-value lại trả lời một câu hỏi khác: nếu giả thuyết không $$H_0$$ đúng thì dữ liệu này bất thường đến đâu. Nó có thể hữu ích trong một số bối cảnh kiểm định nhất định, nhưng không phải câu trả lời trực tiếp cho mối quan tâm khoa học cốt lõi.

## 11. Vì sao bài này mở đường cho thống kê Bayes?

Thống kê Bayes hấp dẫn không phải vì phủ nhận p-value, mà vì hướng đến việc trả lời trực tiếp hơn những câu hỏi ta thực sự quan tâm: xác suất của giả thuyết sau khi quan sát dữ liệu, phân phối của tham số chưa biết, mức độ bất định hiện tại và cách cập nhật niềm tin khi có thông tin mới. Bài học này đóng vai trò khởi động cho Chương 1 bằng cách chỉ ra vì sao nhiều nhà nghiên cứu cảm thấy cách suy luận truyền thống là chưa đủ.

> **3 ý cần nhớ.** Khủng hoảng tái lập không chỉ là lỗi cá nhân của từng nhà nghiên cứu mà còn là vấn đề của cả hệ thống suy luận và cơ chế khuyến khích công bố; p-value dễ bị hiểu sai vì nó trả lời một câu hỏi khác với câu hỏi khoa học cốt lõi; và khi p-value trở thành mục tiêu phải đạt, p-hacking cùng thiên lệch công bố gần như chắc chắn sẽ xuất hiện.

## Giải thích: Tại sao $$p < 0.05$$ không có nghĩa là xác suất sai chỉ 5%?

Hãy đọc chậm bốn bước sau để giải mã nghịch lý lớn nhất của kiểm định thống kê truyền thống:

1. **Phân biệt hai xác suất đảo ngược:** $$p < 0.05$$ kiểm soát $$P(\text{bác bỏ } H_0 \mid H_0 \text{ đúng}) = \alpha = 0.05$$, chứ không kiểm soát tỷ lệ phát hiện giả $$P(H_0 \text{ đúng} \mid \text{bác bỏ } H_0)$$.
2. **Đưa tỷ lệ giả thuyết thật (Base rate) vào phương trình:** Trong nghiên cứu khám phá, phần lớn các giả thuyết ban đầu là không có hiệu ứng (ví dụ chỉ 10% giả thuyết là thật).
3. **Tính cả lực kiểm định (Power = $$1 - \beta$$):** Với cỡ mẫu nhỏ, ngay cả khi hiệu ứng có thật, xác suất phát hiện ra nó có thể chỉ đạt 50%–80%.
4. **Áp dụng định lý Bayes cho 1.000 nghiên cứu:** So sánh số ca dương tính thật và dương tính giả để thấy tỷ lệ phát hiện giả thực sự cao đến mức nào.

### Ví dụ tính toán làm từng bước: 1.000 thí nghiệm với ngưỡng $$\alpha = 0.05$$

Giả sử trong một lĩnh vực khám phá mới, có 1.000 giả thuyết được kiểm định độc lập với tỷ lệ giả thuyết thật là $$10\%$$ ($$100$$ giả thuyết thật, $$900$$ giả thuyết sai), ngưỡng ý nghĩa $$\alpha = 0.05$$ và lực kiểm định $$1 - \beta = 0.80$$:

| Trạng thái thật | Số thí nghiệm | Kết quả $$p < 0.05$$ (có ý nghĩa) | Kết quả $$p \ge 0.05$$ |
| --- | --- | --- | --- |
| Có hiệu ứng thật ($$H_1$$) | $$100$$ | $$100 \times 0.80 = 80$$ (dương tính thật) | $$20$$ (âm tính giả) |
| Không có hiệu ứng ($$H_0$$) | $$900$$ | $$900 \times 0.05 = 45$$ (dương tính giả) | $$855$$ (âm tính thật) |
| **Tổng cộng** | **$$1\,000$$** | **$$80 + 45 = 125$$** | **$$875$$** |

Trong $$125$$ bài báo đạt ngưỡng $$p < 0.05$$ và được xuất bản, tỷ lệ phát hiện giả (False Discovery Rate) là:

$$
P(H_0 \mid p < 0.05) = \frac{45}{125} = 0.36 \quad (36\%!).
$$

Dù mỗi thí nghiệm đều tuân thủ nghiêm ngặt $$\alpha = 0.05$$ và không hề gian lận, hơn **một phần ba** các kết quả "có ý nghĩa thống kê" vẫn là sai lệch ngẫu nhiên!

**Hiểu lầm cần tránh:** Nghĩ rằng $$p = 0.04$$ đồng nghĩa với "chỉ có 4% khả năng giả thuyết không đúng". Khi tỷ lệ nền thấp hoặc cỡ mẫu nhỏ, xác suất giả thuyết không đúng có thể lên tới 30%–50%.

**Kiểm tra nhanh:** Nếu cỡ mẫu nhỏ hơn khiến lực kiểm định giảm xuống còn $$0.20$$ (các thông số khác giữ nguyên), số dương tính thật chỉ còn $$100 \times 0.20 = 20$$, còn dương tính giả vẫn là $$45$$ — khi đó tỷ lệ phát hiện giả vọt lên $$45 / (20 + 45) \approx 69.2\%$$!

---

## Video tham khảo

- [p-values: What they are and how to interpret them](https://www.youtube.com/watch?v=vemZtEM63GY) — StatQuest with Josh Starmer, English. **xem trước**. Giải thích câu hỏi thực sự mà p-value trả lời, bổ trợ cho phần chỉ ra các hiểu lầm thường gặp trong bài.
- [p-hacking: What it is and how to avoid it!](https://www.youtube.com/watch?v=HDCOUXE3HMM) — StatQuest with Josh Starmer, English. Phân tích cách p-hacking nảy sinh từ những lựa chọn phân tích linh hoạt quá mức, làm rõ vì sao nhiều kết quả không thể tái lập.
- [The reproducibility crisis and other problems in science &#124; John Ioannidis](https://www.youtube.com/watch?v=vY9mGJQFdyE) — The Institute of Art and Ideas, English. Bài nói chuyện của John Ioannidis về khủng hoảng tái lập, kết nối việc lạm dụng kiểm định với độ tin cậy của các công bố khoa học.

## Câu hỏi tự luyện

1. Vì sao một nghiên cứu có p-value nhỏ vẫn có thể không tái lập được?
2. Hãy giải thích bằng lời sự khác nhau giữa $$P(\text{dữ liệu} \mid H_0)$$ và $$P(H_0 \mid \text{dữ liệu})$$.
3. Vì sao cỡ mẫu lớn có thể làm một hiệu ứng nhỏ nhưng không có ý nghĩa thực tế vẫn cho p-value rất nhỏ?
4. Hãy nêu một ví dụ đời thường về thiên lệch công bố (publication bias) ngoài lĩnh vực khoa học.

## Tài liệu tham khảo

- Gelman, A. et al. *Bayesian Data Analysis* (3rd ed.), Chapter 1.
- Kruschke, J. *Doing Bayesian Data Analysis* (2nd ed.), Chapter 11.
- McElreath, R. *Statistical Rethinking* (2nd ed.), Chapter 1.
- Wasserstein, R. L., & Lazar, N. A. (2016). The ASA Statement on p-Values.

---

*Bài học tiếp theo: [1.2 Xác suất như Độ tin cậy - Quan điểm Bayes]({{ site.baseurl }}/contents/vi/chapter01/01_02_probability_as_plausibility/)*
