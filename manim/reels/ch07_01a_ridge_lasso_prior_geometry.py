import json, math, os
import numpy as np
from common import *


class RidgeLassoPriorGeometry(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 07 · BÀI 7.1",
            "Điều chuẩn bằng Prior:\nRidge (L₂ = Normal) vs Lasso (L₁ = Laplace)",
            "Vì sao Prior hình Thoi ép hệ số về đúng 0 còn Hình Tròn chỉ co nhỏ",
            hold=2.0,
        )

        mark("s1")
        c = cap("1. Không điều chuẩn: Đường bậc cao uốn éo bám nhiễu (Overfitting)!", 21, RED)
        self.play(FadeIn(c), run_time=0.5)

        ax = Axes(x_range=[0, 6, 1], y_range=[-2, 6, 2], x_length=7.4, y_length=4.6,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.0, 0])
        xs_d = np.linspace(0.5, 5.5, 9)
        ys_d = [0.6 + 0.55 * x + np.sin(x * 2.1) * 0.65 for x in xs_d]
        dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.10, color=WHITE) for x, y in zip(xs_d, ys_d)])
        over_c = ax.plot(lambda x: 0.6 + 0.55 * x + 1.1 * math.sin(3.4 * x), x_range=[0.4, 5.6], color=RED, stroke_width=3.5)
        smooth_c = ax.plot(lambda x: 0.6 + 0.55 * x, x_range=[0.4, 5.6], color=GREEN, stroke_width=4.5)
        st = para("Đường ĐỎ (Prior rộng) thuộc lòng cả nhiễu → Dự đoán tệ trên dữ liệu mới!\nĐặt Prior hẹp (Đường XANH) phạt trọng số lớn giúp đường cong mượt và tổng quát!", 19, WHITE, y=-2.55, w=7.6)

        self.play(Create(ax), FadeIn(dots), Create(over_c), FadeIn(st), run_time=2.0)
        self.wait(1.4)
        self.play(ReplacementTransform(over_c, smooth_c), run_time=2.0)
        self.wait(1.4)

        # Act 2: L2 Circle vs L1 Diamond geometry
        mark("s2")
        wipe(self, keep=[c], rt=0.45)
        c = swap_cap(self, c, cap("2. Hình học Prior: Hình Tròn (Normal) vs Hình Thoi (Laplace)", 21, GOLD))
        ax2 = Axes(x_range=[-2.5, 2.5, 1], y_range=[-2.5, 2.5, 1], x_length=4.8, y_length=4.8,
                   axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        circ = Circle(radius=1.35, color=BLUE, fill_color=BLUE, fill_opacity=0.22, stroke_width=3.5).move_to(ax2.c2p(0, 0))
        diam = Polygon(ax2.c2p(1.55, 0), ax2.c2p(0, 1.55), ax2.c2p(-1.55, 0), ax2.c2p(0, -1.55),
                       color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=3.5)
        ell = Ellipse(width=2.6, height=1.1, color=RED, stroke_width=3).rotate(0.55).move_to(ax2.c2p(1.65, 1.35))
        corner = Dot(ax2.c2p(0, 1.55), radius=0.13, color=GREEN)
        st2 = para("• Prior Normal (Hình tròn xanh) = Ridge L₂: Co cả β₁, β₂ nhỏ lại.\n• Prior Laplace (Hình thoi vàng) = Lasso L₁: Đường đồng mức hay chạm GÓC NHỌN (β₁ = 0)!", 18, GOLD, y=-2.85, w=7.6)

        self.play(Create(ax2), FadeIn(circ), FadeIn(ell), run_time=1.4)
        self.wait(1.2)
        self.play(ReplacementTransform(circ, diam), FadeIn(corner, scale=1.5), FadeIn(st2), run_time=2.0)
        self.wait(1.8)

        box = RoundedRectangle(width=7.8, height=1.35, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -4.95, 0])
        form = para("Ánh xạ chính xác:  MAP với Prior Normal(0, τ²)  ⇔  Hồi quy Ridge (λ = σ² / τ²)\nPrior càng hẹp (τ nhỏ) → Co cụm càng mạnh!", 18, GOLD, y=-4.95, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
