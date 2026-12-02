import json, math, os
from common import *


class Lab1TwoBoxesBayes(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 12 · LAB 1",
            "Bài toán 2 Hộp Linh kiện:\nNhặt được 1 Chiếc Lỗi → Từ Hộp nào ra?",
            "Giải từng bước bằng Sơ đồ Cây & Bảng Bayes 4 cột",
            hold=2.0,
        )

        mark("s1")
        c = cap("Chọn ngẫu nhiên 1 trong 2 hộp (50% / 50%) → Rút ra 1 linh kiện LỖI!", 21, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        b1 = RoundedRectangle(width=3.55, height=2.2, corner_radius=0.16, color=BLUE, fill_color=CELL, fill_opacity=0.95).move_to([-1.95, 2.7, 0])
        t1 = para("HỘP A (Prior 50%)\n8 Tốt · 2 Lỗi\n\nP(Lỗi | A) = 20%", 19, BLUE, x=-1.95, y=2.7, w=3.2)
        b2 = RoundedRectangle(width=3.55, height=2.2, corner_radius=0.16, color=RED, fill_color=CELL, fill_opacity=0.95).move_to([1.95, 2.7, 0])
        t2 = para("HỘP B (Prior 50%)\n5 Tốt · 5 Lỗi\n\nP(Lỗi | B) = 50%", 19, RED, x=1.95, y=2.7, w=3.2)

        self.play(FadeIn(b1), FadeIn(t1), FadeIn(b2), FadeIn(t2), run_time=1.8)

        # Live probability split bar: 0.5*0.2 = 0.10 (A) vs 0.5*0.5 = 0.25 (B) -> 28.6% vs 71.4%
        mark("s2")
        bar_a = Rectangle(width=7.2 * (0.10 / 0.35), height=0.95, color=BLUE, fill_color=BLUE, fill_opacity=0.85).move_to([-3.6 + 3.6 * (0.10 / 0.35), -0.1, 0])
        bar_b = Rectangle(width=7.2 * (0.25 / 0.35), height=0.95, color=RED, fill_color=RED, fill_opacity=0.85).next_to(bar_a, RIGHT, buff=0)
        la = Text("A: 28.6%", font=FONT, font_size=18, color=WHITE).move_to(bar_a)
        lb = Text("Hộp B: 71.4% (0.25 / 0.35)", font=FONT, font_size=18, color=WHITE).move_to(bar_b)
        st = para("• Nhánh A & Lỗi: 0.50 × 0.20 = 0.10\n• Nhánh B & Lỗi: 0.50 × 0.50 = 0.25  ⇒  Tổng P(Lỗi) = 0.35!\n⇒ P(Hộp B | Lỗi) = 0.25 / 0.35 = 71.4%!", 19, GOLD, y=-1.85, w=7.6)

        self.play(FadeIn(bar_a), FadeIn(bar_b), FadeIn(la), FadeIn(lb), FadeIn(st), run_time=2.2)
        self.wait(2.2)

        box = RoundedRectangle(width=7.8, height=1.35, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -4.3, 0])
        form = para("Mẹo Lab 1 không bao giờ nhầm: Viết rõ Prior × Likelihood = Joint,\nrồi chia cho tổng cột Joint (Evidence) là ra ngay Posterior!", 18, GOLD, y=-4.3, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
