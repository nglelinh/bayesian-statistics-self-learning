import json, math, os
import numpy as np
from common import *


class WaicLooParetoK(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 08 · BÀI 8.2",
            "WAIC & PSIS-LOO:\nĐo Dự báo Ngoài mẫu & Soi Điểm Lệch Pareto k",
            "Tại sao không thể dùng R² trong mẫu để chọn mô hình?",
            hold=2.0,
        )

        mark("s1")
        c = cap("1. So sánh ELPD (LOO): Chênh lệch ΔELPD có lớn hơn 2×SE không?", 21, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        # Forest plot comparing Model A (Baseline) vs Model B (Nonlinear)
        ax1 = NumberLine(x_range=[-35, 5, 10], length=7.0, color=DIM, include_numbers=False).move_to([0, 2.3, 0])
        xl1 = VGroup(*[Text(str(x), font=FONT, font_size=15, color=DIM).next_to(ax1.n2p(x), DOWN, buff=0.12) for x in [-30, -20, -10, 0]])
        z_l = DashedLine(ax1.n2p(0) + UP * 1.4, ax1.n2p(0) + DOWN * 0.2, color=GOLD, stroke_width=2.5)

        # Model B at 0 (best), Model A at -22 +- 4.5 (SE)
        dot_b = Dot(ax1.n2p(0) + UP * 1.0, radius=0.13, color=GREEN)
        lbl_b = Text("Mô hình B (Tốt nhất): ELPD = 0", font=FONT, font_size=17, color=GREEN).next_to(dot_b, LEFT, buff=0.2)
        dot_a = Dot(ax1.n2p(-22) + UP * 0.45, radius=0.13, color=RED)
        err_a = Line(ax1.n2p(-22 - 4.5) + UP * 0.45, ax1.n2p(-22 + 4.5) + UP * 0.45, color=RED, stroke_width=4)
        lbl_a = Text("Mô hình A: Δ = −22 ± 4.5 SE", font=FONT, font_size=17, color=RED).next_to(err_a, RIGHT, buff=0.2)

        st1 = para("|ΔELPD| = 22 > 2 × SE (9.0) ⇒ Mô hình B vượt trội rõ rệt ngoài mẫu!", 19, GREEN, y=0.75, w=7.6)
        self.play(Create(ax1), FadeIn(xl1), Create(z_l), FadeIn(dot_b), FadeIn(lbl_b), FadeIn(dot_a), Create(err_a), FadeIn(lbl_a), FadeIn(st1), run_time=2.2)
        self.wait(1.8)

        # Act 2: Pareto k diagnostic scatter plot (point #17 has k = 0.92 > 0.7!)
        mark("s2")
        c = swap_cap(self, c, cap("2. Chẩn đoán Pareto k: Bắt sống điểm ảnh hưởng mạnh k > 0.7!", 21, RED))
        ax2 = Axes(x_range=[0, 26, 5], y_range=[0, 1.15, 0.35], x_length=7.4, y_length=3.0,
                   axis_config={"color": DIM, "include_tip": False}).move_to([0, -2.15, 0])
        k_thr = DashedLine(ax2.c2p(0, 0.7), ax2.c2p(26, 0.7), color=RED, stroke_width=2.8)
        k_lbl = Text("Ngưỡng báo động k = 0.7", font=FONT, font_size=15, color=RED).next_to(k_thr, UP, buff=0.06).shift(RIGHT * 1.5)
        rng = np.random.default_rng(802)
        pts = VGroup()
        for i in range(1, 26):
            kv = 0.94 if i == 17 else float(rng.uniform(0.05, 0.42))
            col = RED if kv > 0.7 else BLUE
            pts.add(Dot(ax2.c2p(i, kv), radius=0.12 if kv > 0.7 else 0.075, color=col))
        st2 = para("Điểm #17 có k = 0.94 > 0.7: Quan sát quá có sức kéo (ngoại lai)! Cần xem lại hoặc chạy LOO chính xác.", 18, GOLD, y=-4.65, w=7.6)

        self.play(Create(ax2), Create(k_thr), FadeIn(k_lbl), LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.04), FadeIn(st2), run_time=2.2)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
