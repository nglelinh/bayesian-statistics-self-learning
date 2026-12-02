import json, math, os
from common import *


class HorseshoeVsRidgePip(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 07 · BÀI 7.3",
            "Chọn Biến Bằng Horseshoe Prior & PIP:\nÉp Nhiễu về 0 — Giữ Nguyên Tín hiệu Mạnh!",
            "Phân biệt Gaussian (co đều) vs Horseshoe (nhọn cực ở 0, đuôi dày)",
            hold=2.0,
        )

        mark("s1")
        c = cap("5 biến đầu vào: Chỉ X₁ mạnh thật, X₂..X₅ là nhiễu → Prior nào lọc sạch?", 20, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        # True signal beta1 = 3.0, noise beta2..beta5 near 0.35 (Ridge shrinks ALL, Horseshoe crushes noise & spares signal!)
        true_v = [3.0, 0.35, -0.30, 0.25, -0.20]
        ridge_v = [2.2, 0.22, -0.19, 0.16, -0.13]
        horse_v = [2.95, 0.02, -0.01, 0.01, -0.01]
        names = ["X₁ (Thật)", "X₂ (Nhiễu)", "X₃ (Nhiễu)", "X₄ (Nhiễu)", "X₅ (Nhiễu)"]

        ax = Axes(x_range=[0.5, 5.5, 1], y_range=[-1, 3.5, 1], x_length=7.4, y_length=4.8,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(nm, font=FONT, font_size=14, color=DIM).next_to(ax.c2p(i + 1, -1), DOWN, buff=0.12) for i, nm in enumerate(names)])
        z_l = DashedLine(ax.c2p(0.5, 0), ax.c2p(5.5, 0), color=DIM, stroke_width=2)

        def make_bars(vals, col):
            g = VGroup()
            for i, v in enumerate(vals):
                y0 = ax.c2p(i + 1, 0)[1]
                y1 = ax.c2p(i + 1, v)[1]
                h = max(0.04, abs(y1 - y0))
                r = Rectangle(width=0.65, height=h, color=col, fill_color=col, fill_opacity=0.80).move_to([ax.c2p(i + 1, 0)[0], 0.5 * (y0 + y1), 0])
                g.add(r)
            return g

        b_raw = make_bars(true_v, RED)
        b_ridge = make_bars(ridge_v, BLUE)
        b_horse = make_bars(horse_v, GREEN)

        st = para("1. MLE thô (Đỏ): Cả 4 biến nhiễu đều nhảy lung tung khác 0!", 19, RED, y=-2.85, w=7.6)
        self.play(Create(ax), FadeIn(xl), Create(z_l), FadeIn(b_raw), FadeIn(st), run_time=1.6)
        self.wait(1.4)

        mark("s2")
        st2 = para("2. Ridge / Gaussian (Xanh): Co nhiễu nhỏ lại NHƯNG làm tụt cả tín hiệu thật X₁ (3.0 → 2.2)!", 19, BLUE, y=-2.85, w=7.6)
        self.play(ReplacementTransform(b_raw, b_ridge), ReplacementTransform(st, st2), run_time=2.2)
        self.wait(1.8)

        mark("s3")
        st3 = para("3. Horseshoe Prior (Xanh lá): Ép sạch X₂..X₅ về 0, GIỮ NGUYÊN tín hiệu X₁ = 2.95!", 19, GREEN, y=-2.85, w=7.6)
        self.play(ReplacementTransform(b_ridge, b_horse), ReplacementTransform(st2, st3), run_time=2.2)
        self.wait(1.8)

        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("PIP (Posterior Inclusion Probability): Xác suất biến Xⱼ thực sự thuộc mô hình!\nKhi đa cộng tuyến X₂ ≈ X₃: PIP chia đôi ~50% cho mỗi biến thay vì chọn mù!", 18, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
