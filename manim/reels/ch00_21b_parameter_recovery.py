import json, os
from common import *

class ParameterRecoverySbc(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.21 (VIDEO 2/2)", "Kiểm chứng Mô hình Bayes:\nKhôi phục Tham số (Parameter Recovery) & SBC")
        c = cap("Bài test sống còn: Mô hình có khôi phục được θ_thật không?", 27, GOLD)
        self.add(c)

        # S1: 3-step Parameter Recovery loop
        t0 = start_vo("s1")
        b1 = RoundedRectangle(width=7.4, height=1.2, corner_radius=0.16, color=GOLD, fill_color=CELL, fill_opacity=0.94).move_to([0, 3.4, 0])
        t1 = para("1. Chọn trước tham số thật: θ_true = (α = 2.0, β = 1.5)", 22, GOLD, y=3.4, w=6.9)
        b2 = RoundedRectangle(width=7.4, height=1.2, corner_radius=0.16, color=BLUE, fill_color=CELL, fill_opacity=0.94).move_to([0, 1.5, 0])
        t2 = para("2. Sinh dữ liệu giả lập y_fake ~ Likelihood(θ_true)", 22, BLUE, y=1.5, w=6.9)
        b3 = RoundedRectangle(width=7.4, height=1.2, corner_radius=0.16, color=GREEN, fill_color=CELL, fill_opacity=0.94).move_to([0, -0.4, 0])
        t3 = para("3. Chạy MCMC trên y_fake → kiểm tra θ_true ∈ 95% HDI!", 22, GREEN, y=-0.4, w=6.9)
        a1 = Arrow(b1.get_bottom(), b2.get_top(), buff=0.08, color=GOLD)
        a2 = Arrow(b2.get_bottom(), b3.get_top(), buff=0.08, color=BLUE)
        st = para("Trước khi tin vào kết quả trên dữ liệu thật, hãy thử xem mô hình có giải nổi dữ liệu do chính nó sinh ra!", 21, WHITE, y=-1.8, w=7.6)
        self.play(FadeIn(b1), FadeIn(t1), Create(a1), FadeIn(b2), FadeIn(t2), Create(a2), FadeIn(b3), FadeIn(t3), FadeIn(st), run_time=3.0)
        end_vo("s1", t0)

        # S2: If recovery fails -> bug in code or non-identifiable model!
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Nếu KHÔNG khôi phục được θ_true: Báo động đỏ ngay lập tức!", 26, RED))
        st2 = para("Có 2 nguyên nhân: (1) Lỗi gõ công thức/code, hoặc (2) Mô hình không định danh được tham số!", 21, RED, y=-1.8, w=7.6)
        self.play(ReplacementTransform(st, st2), run_time=2.0)
        st = st2
        end_vo("s2", t0)

        # S3: Non-identifiability example: y ~ Normal(a + b, sigma)
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Ví dụ Không định danh: y ~ Normal(a + b, σ) → vô số cặp (a, b)!", 26, GOLD))
        box_n = RoundedRectangle(width=7.6, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.4, 0])
        n_txt = para("Nếu a + b = 5, thì (a=2, b=3) hay (a=100, b=−95) cho cùng dữ liệu y!\nBài test khôi phục tham số lập tức lật tẩy hai đường trace trôi dạt ngược chiều!", 21, WHITE, y=-3.4, w=7.1)
        self.play(FadeIn(box_n), FadeIn(n_txt), run_time=2.0)
        end_vo("s3", t0)

        # S4: Simulation-Based Calibration (SBC)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Nâng cấp chuyên sâu: Simulation-Based Calibration (SBC)", 27, BLUE))
        st4 = para("Lặp lại quy trình khôi phục 500 lần với θ_true ~ Prior: nếu thuật toán đúng, hạng của θ_true phải Đều!", 21, BLUE, y=-1.8, w=7.6)
        self.play(ReplacementTransform(st, st4), run_time=2.0)
        st = st4
        end_vo("s4", t0)

        # S5: Reading SBC histogram (flat = calibrated, U-shape = overconfident!)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Đọc biểu đồ SBC: Phẳng = Chuẩn | Chữ U = Quá tự tin!", 28, RED))
        st5 = para("Biểu đồ hạng SBC cong hình chữ U báo hiệu hậu nghiệm quá hẹp (quá tự tin); hình vòm là quá rộng!", 21, RED, y=-1.8, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=1.8)
        st = st5
        end_vo("s5", t0)

        # S6: Checking prior sensitivity by simulation
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Kiểm tra độ nhạy Prior: Đổi Prior khác, hậu nghiệm đổi nhiều không?", 25, GREEN))
        st6 = para("Chạy lại với 2–3 prior khác nhau: nếu kết luận giữ vững, bằng chứng dữ liệu đang rất thuyết phục!", 21, GREEN, y=-1.8, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Bridge to full Principled Bayesian Workflow (Betancourt / Gelman)
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Quy trình Bayes chuẩn mực: Prior Check → Recovery → Fit → PPC", 25, GOLD))
        st7 = para("Mô phỏng biến suy diễn Bayes từ 'hộp đen tin mù quáng' thành kỹ nghệ kiểm chứng chặt chẽ!", 21, GOLD, y=-1.8, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.4, 0])
        form = para("Parameter Recovery: θ_true → y_fake → MCMC → Kiểm tra θ_true ∈ HDI!\nLuôn test mô hình trên dữ liệu giả lập trước khi dùng trên dữ liệu thật.", 21, GOLD, y=-5.4, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
