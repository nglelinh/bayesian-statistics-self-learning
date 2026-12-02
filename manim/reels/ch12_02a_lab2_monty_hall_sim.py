import json, math, os
import numpy as np
from common import *


class Lab2MontyHallSim(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 12 · LAB 2",
            "Kiểm chứng Monty Hall bằng Monte Carlo:\nGiữ Cửa (33.3%) vs Đổi Cửa (66.7%)!",
            "Mô phỏng 300 ván chơi hội tụ khít về lý thuyết Bayes",
            hold=2.0,
        )

        mark("s1")
        c = cap("3 cánh cửa: Bạn chọn Cửa #1 — MC mở Cửa #3 có DÊ! Đổi hay Giữ?", 21, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        d1 = RoundedRectangle(width=1.9, height=2.2, corner_radius=0.14, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([-2.4, 2.5, 0])
        d2 = RoundedRectangle(width=1.9, height=2.2, corner_radius=0.14, color=GREEN, fill_color=CELL, fill_opacity=0.95).move_to([0.0, 2.5, 0])
        d3 = RoundedRectangle(width=1.9, height=2.2, corner_radius=0.14, color=RED, fill_color="#281418", fill_opacity=0.95).move_to([2.4, 2.5, 0])
        t1 = para("CỬA 1\n(Bạn chọn)\nP = 1/3", 18, GOLD, x=-2.4, y=2.5, w=1.7)
        t2 = para("CỬA 2\n(ĐỔI sang)\nP = 2/3!", 18, GREEN, x=0.0, y=2.5, w=1.7)
        t3 = para("CỬA 3\n(Mở: DÊ!)\nP = 0", 18, RED, x=2.4, y=2.5, w=1.7)

        self.play(FadeIn(d1), FadeIn(t1), FadeIn(d2), FadeIn(t2), FadeIn(d3), FadeIn(t3), run_time=1.8)

        # Live convergence curve over 300 Monte Carlo games!
        mark("s2")
        ax = Axes(x_range=[0, 300, 60], y_range=[0, 1, 0.25], x_length=7.4, y_length=3.4,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, -1.5, 0])
        xl = VGroup(*[Text(str(x), font=FONT, font_size=14, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.1) for x in [0, 60, 120, 180, 240, 300]])
        l_sw = DashedLine(ax.c2p(0, 2 / 3), ax.c2p(300, 2 / 3), color=GREEN, stroke_width=2.5)
        l_st = DashedLine(ax.c2p(0, 1 / 3), ax.c2p(300, 1 / 3), color=RED, stroke_width=2.5)

        rng = np.random.default_rng(1202)
        cars = rng.integers(0, 3, size=300)
        sw_win = np.cumsum(cars != 0) / np.arange(1, 301)
        st_win = np.cumsum(cars == 0) / np.arange(1, 301)

        c_sw = VMobject(color=GREEN, stroke_width=3.8).set_points_as_corners([ax.c2p(i + 1, sw_win[i]) for i in range(0, 300, 3)])
        c_st = VMobject(color=RED, stroke_width=3.8).set_points_as_corners([ax.c2p(i + 1, st_win[i]) for i in range(0, 300, 3)])
        note = para("Chạy 300 ván Python: ĐỔI cửa hội tụ về 66.7% (Xanh) — GIỮ cửa chỉ 33.3% (Đỏ)!\nMC cố tình né xe nên dồn toàn bộ xác suất 2/3 của hai cửa kia sang Cửa #2!", 18, GOLD, y=-4.6, w=7.6)

        self.play(Create(ax), FadeIn(xl), Create(l_sw), Create(l_st), run_time=1.0)
        self.play(Create(c_sw), Create(c_st), run_time=4.0, rate_func=linear)
        self.play(FadeIn(note), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
