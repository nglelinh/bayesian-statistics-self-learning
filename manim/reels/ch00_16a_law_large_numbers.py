import json, os
import numpy as np
from common import *

class LawLargeNumbers(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.16 (VIDEO 1/2)", "Luật Số Lớn (LLN):\nTừ Tung đồng xu đến Hội tụ MCMC")
        c = cap("Luật Số Lớn: Trung bình mẫu hội tụ về Kỳ vọng thật", 28, GOLD)
        self.add(c)

        # S1: Running mean of coin flips p = 0.5 up to n = 500
        t0 = start_vo("s1")
        axes = Axes(x_range=[0, 500, 100], y_range=[0, 1, 0.2], x_length=7.4, y_length=4.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.2, 0])
        true_line = DashedLine(axes.c2p(0, 0.5), axes.c2p(500, 0.5), color=GOLD, stroke_width=3)
        rng = np.random.default_rng(16)
        flips = rng.binomial(1, 0.5, 500)
        cum_mean = np.cumsum(flips) / np.arange(1, 501)
        idx = np.linspace(0, 499, 100).astype(int)
        path = VMobject(color=BLUE, stroke_width=3.5).set_points_as_corners([axes.c2p(i+1, cum_mean[i]) for i in idx])
        st = para("Tung đồng xu cân đối (p = 0.5): 20 lần đầu dao động mạnh, nhưng tới 500 lần bám chặt vạch vàng 0.5!", 21, WHITE, y=-1.6, w=7.6)
        self.play(Create(axes), Create(true_line), Create(path), FadeIn(st), run_time=3.2)
        end_vo("s1", t0)

        # S2: Add 2 more independent trajectories -> all converge to 0.5!
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Chạy thêm 2 chuỗi độc lập: Tất cả cùng hội tụ về 0.5!", 28, GREEN))
        f2 = rng.binomial(1, 0.5, 500); cm2 = np.cumsum(f2) / np.arange(1, 501)
        f3 = rng.binomial(1, 0.5, 500); cm3 = np.cumsum(f3) / np.arange(1, 501)
        p2 = VMobject(color=GREEN, stroke_width=3).set_points_as_corners([axes.c2p(i+1, cm2[i]) for i in idx])
        p3 = VMobject(color=RED, stroke_width=3).set_points_as_corners([axes.c2p(i+1, cm3[i]) for i in idx])
        st2 = para("Khởi đầu hoàn toàn khác nhau, nhưng Luật Số Lớn kéo mọi đường trung bình về đúng p = 0.5!", 21, GREEN, y=-1.6, w=7.6)
        self.play(Create(p2), Create(p3), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: Gambler's Fallacy warning! (LLN is NOT about "balancing out"!)
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Bẫy Ngụy biện Con bạc: Đồng xu KHÔNG có trí nhớ!", 28, RED))
        st3 = para("Ra 5 mặt ngửa liên tiếp KHÔNG làm mặt sấp dễ ra hơn ở lần 6 — LLN hội tụ do pha loãng, không phải bù trừ!", 21, RED, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st3), run_time=2.0)
        st = st3
        end_vo("s3", t0)

        # S4: Weak vs Strong LLN intuition
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Luật Số Lớn Yếu vs Mạnh: Đảm bảo toán học chặt chẽ", 28, BLUE))
        st4 = para("Xác suất |X̄ₙ − μ| > ε tiến về 0 (Yếu), và hầu như mọi chuỗi vô hạn đều hội tụ về μ (Mạnh)!", 21, BLUE, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st4), run_time=1.8)
        st = st4
        end_vo("s4", t0)

        # S5: Counterexample: Cauchy distribution breaks LLN!
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Phản ví dụ: Phân phối Cauchy phá vỡ Luật Số Lớn!", 28, RED))
        box_c = RoundedRectangle(width=7.6, height=1.5, corner_radius=0.2, color=RED, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.3, 0])
        c_txt = para("Phân phối Cauchy có kỳ vọng không tồn tại: trung bình 10.000 mẫu Cauchy\nvẫn nhảy loạn xạ hệt như 1 mẫu duy nhất — không bao giờ hội tụ!", 21, WHITE, y=-3.3, w=7.1)
        self.play(FadeIn(box_c), FadeIn(c_txt), run_time=2.0)
        end_vo("s5", t0)

        # S6: Ergodic theorem for MCMC (dependent samples still converge!)
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Định lý Ergodic: LLN vẫn đúng cho chuỗi MCMC phụ thuộc!", 26, GOLD))
        st6 = para("Nhờ định lý Ergodic, trung bình các mẫu MCMC dù có tự tương quan vẫn hội tụ về kỳ vọng hậu nghiệm!", 21, GOLD, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Practical check: Trace plot & Running mean plot
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Chẩn đoán thực tế: Kiểm tra biểu đồ trung bình trượt", 28, GREEN))
        st7 = para("Nếu đường trung bình trượt của chuỗi MCMC vẫn đang trôi dốc, bạn cần lấy thêm mẫu!", 21, GREEN, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.4, 0])
        form = para("LLN: X̄ₙ = (1/n)∑Xᵢ  →  E[X] khi n → ∞  (nếu E[|X|] < ∞)\nXương sống đảm bảo mọi mô phỏng Monte Carlo & MCMC hội tụ!", 21, GOLD, y=-5.4, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
