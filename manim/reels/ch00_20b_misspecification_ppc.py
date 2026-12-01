import json, os
from common import *

class ModelMisspecificationPpc(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.20 (VIDEO 2/2)", "Sai đặc tả Mô hình (Misspecification) &\nPhản biện bằng Posterior Predictive Check")
        c = cap("Nhận diện Sai đặc tả Mô hình bằng PPC", 30, GOLD)
        self.add(c)

        # S1: 3-step PPC loop cards
        t0 = start_vo("s1")
        b1 = RoundedRectangle(width=7.4, height=1.2, corner_radius=0.16, color=BLUE, fill_color=CELL, fill_opacity=0.94).move_to([0, 3.4, 0])
        t1 = para("1. Khớp mô hình → lấy hậu nghiệm p(θ | y)", 22, BLUE, y=3.4, w=6.9)
        b2 = RoundedRectangle(width=7.4, height=1.2, corner_radius=0.16, color=GOLD, fill_color=CELL, fill_opacity=0.94).move_to([0, 1.5, 0])
        t2 = para("2. Sinh hàng trăm bộ dữ liệu giả lập y_rep ~ p(ỹ | y)", 22, GOLD, y=1.5, w=6.9)
        b3 = RoundedRectangle(width=7.4, height=1.2, corner_radius=0.16, color=GREEN, fill_color=CELL, fill_opacity=0.94).move_to([0, -0.4, 0])
        t3 = para("3. Xếp chồng y_rep lên y thật: Có khớp hình dáng & đuôi không?", 21, GREEN, y=-0.4, w=6.9)
        a1 = Arrow(b1.get_bottom(), b2.get_top(), buff=0.08, color=BLUE)
        a2 = Arrow(b2.get_bottom(), b3.get_top(), buff=0.08, color=GOLD)
        st = para("Nếu mô hình đúng cơ chế sinh dữ liệu, dữ liệu thật y phải trông giống y như một mẫu y_rep!", 21, WHITE, y=-1.8, w=7.6)
        self.play(FadeIn(b1), FadeIn(t1), Create(a1), FadeIn(b2), FadeIn(t2), Create(a2), FadeIn(b3), FadeIn(t3), FadeIn(st), run_time=3.0)
        end_vo("s1", t0)

        # S2: Example 1: Zero-inflated count data vs plain Poisson
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Ví dụ 1: Dữ liệu nhiều số 0 (Zero-inflated) vs Poisson thuần", 26, RED))
        st2 = para("Dữ liệu thật có 40% số 0, nhưng Poisson thuần chỉ sinh ra 5% số 0 → PPC báo động ngay!", 21, RED, y=-1.8, w=7.6)
        self.play(ReplacementTransform(st, st2), run_time=2.0)
        st = st2
        end_vo("s2", t0)

        # S3: Example 2: Bimodal data vs Single Normal
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Ví dụ 2: Dữ liệu 2 đỉnh (Bimodal) vs 1 phân phối Chuẩn", 27, GOLD))
        st3 = para("1 đường Chuẩn sẽ đặt đỉnh vào ngay vùng trũng giữa 2 cụm → cần Mô hình Hỗn hợp (Mixture Model)!", 21, GOLD, y=-1.8, w=7.6)
        self.play(ReplacementTransform(st, st3), run_time=2.0)
        st = st3
        end_vo("s3", t0)

        # S4: Example 3: Grouped data ignoring hierarchy (pseudoreplication)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Ví dụ 3: Bỏ qua cấu trúc nhóm (Giả lặp — Pseudoreplication)", 26, BLUE))
        box_g = RoundedRectangle(width=7.6, height=1.5, corner_radius=0.2, color=BLUE, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.4, 0])
        g_txt = para("100 bệnh nhân ở 5 bệnh viện KHÔNG phải 100 mẫu độc lập hoàn toàn!\nBỏ qua nhóm làm SE ảo quá nhỏ → cần mô hình Bayes phân cấp!", 21, WHITE, y=-3.4, w=7.1)
        self.play(FadeIn(box_g), FadeIn(g_txt), run_time=2.0)
        end_vo("s4", t0)

        # S5: High R^2 does NOT prove assumptions hold!
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Cảnh báo: R² = 0.95 vẫn có thể sai đặc tả nghiêm trọng!", 27, RED))
        st5 = para("R² cao không bảo vệ bạn khỏi dự báo ngoại suy sai hay khoảng bất định quá hẹp — luôn chạy PPC!", 21, RED, y=-1.8, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=1.8)
        st = st5
        end_vo("s5", t0)

        # S6: Bayesian p-value on test statistics T(y) (min, max, skew, zeros)
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Kiểm tra các thống kê cực trị: min, max, tỷ lệ số 0 của y_rep", 26, GREEN))
        st6 = para("Đừng chỉ so trung bình y_rep — hãy so giá trị lớn nhất, độ lệch và tỷ lệ số 0 với dữ liệu thật!", 21, GREEN, y=-1.8, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Compare candidate models via LOO-CV / WAIC
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("So sánh phiên bản mô hình cũ vs mới bằng LOO-CV & WAIC", 26, GOLD))
        st7 = para("Khi nâng cấp từ Poisson → Negative Binomial hay Normal → Student-t, dùng LOO-CV xác nhận cải thiện!", 21, GOLD, y=-1.8, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing summary
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.4, 0])
        form = para("PPC = Sinh lại y_rep từ hậu nghiệm & So trực tiếp với y thật!\nMô hình tốt phải tái tạo được đặc trưng quan trọng của thực tế.", 21, GOLD, y=-5.4, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
