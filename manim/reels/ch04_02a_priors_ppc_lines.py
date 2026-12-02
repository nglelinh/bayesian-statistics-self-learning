import json, math, os
import numpy as np
from common import *


class PriorsPpcLines(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 04 · BÀI 4.2",
            "Chọn Prior cho Hồi quy:\nPrior Quá rộng sinh ra Dự báo Phi lý!",
            "Chuẩn hóa dữ liệu & Prior Predictive Check trên đường thẳng",
            hold=2.0,
        )

        mark("s1")
        c = cap("1. Prior phẳng vô lý β ~ Normal(0, 100): Đường thẳng bay loạn!", 21, RED)
        self.play(FadeIn(c), run_time=0.5)

        ax = Axes(x_range=[-2, 2, 1], y_range=[-4, 4, 2], x_length=7.4, y_length=5.0,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"{x:+.0f} SD", font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, -4), DOWN, buff=0.12) for x in [-2, -1, 0, 1, 2]])
        zone = Rectangle(width=7.4, height=5.0 * (4.0 / 8.0), color=GREEN, fill_color=GREEN, fill_opacity=0.10, stroke_width=1.5).move_to(ax.c2p(0, 0))

        rng = np.random.default_rng(402)
        wild_lines = VGroup()
        for _ in range(24):
            a_s = rng.normal(0, 2.2)
            b_s = rng.normal(0, 8.0)
            y1 = max(-4.0, min(4.0, a_s - 2.0 * b_s))
            y2 = max(-4.0, min(4.0, a_s + 2.0 * b_s))
            wild_lines.add(Line(ax.c2p(-2, y1), ax.c2p(2, y2), color=RED, stroke_width=2.2, stroke_opacity=0.55))

        st = para("Vùng xanh lá là phạm vi thực tế (±2 độ lệch chuẩn).\nPrior quá rộng β ~ Normal(0, 100) vẽ toàn đường thẳng DỐC ĐỨNG phi vật lý!", 19, RED, y=-2.95, w=7.6)
        self.play(Create(ax), FadeIn(xl), FadeIn(zone), run_time=1.0)
        self.play(LaggedStart(*[Create(l) for l in wild_lines], lag_ratio=0.07), FadeIn(st), run_time=2.8)
        self.wait(1.8)

        # Act 2: Standardize X & Y + Weakly Informative Prior Normal(0, 1) -> crisp realistic lines!
        mark("s2")
        c = swap_cap(self, c, cap("2. Chuẩn hóa X, Y + Prior thông tin yếu β ~ Normal(0, 1)!", 22, GREEN))
        good_lines = VGroup()
        for _ in range(24):
            a_s = rng.normal(0, 0.35)
            b_s = rng.normal(0, 0.85)
            good_lines.add(Line(ax.c2p(-2, a_s - 2.0 * b_s), ax.c2p(2, a_s + 2.0 * b_s), color=GREEN, stroke_width=2.2, stroke_opacity=0.55))

        st2 = para("Sau khi chuẩn hóa (Mean = 0, SD = 1) và đặt α ~ N(0, 0.5), β ~ N(0, 1):\nMọi đường Prior Predictive đều nằm gọn trong vùng dữ liệu hợp lý!", 19, GREEN, y=-2.95, w=7.6)
        self.play(ReplacementTransform(wild_lines, good_lines), ReplacementTransform(st, st2), run_time=2.8)
        self.wait(2.0)

        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.05, 0])
        form = para("Bộ Prior khởi đầu vàng (sau khi chuẩn hóa Z-score):\nα ~ Normal(0, 0.5)   |   β ~ Normal(0, 1)   |   σ ~ Exponential(1)", 20, GOLD, y=-5.05, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
