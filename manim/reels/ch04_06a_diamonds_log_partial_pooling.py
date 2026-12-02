import json, math, os
import numpy as np
from common import *


class DiamondsLogPartialPooling(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 04 · BÀI 4.6 (CASE STUDY NÂNG CAO)",
            "Giá Kim cương: Từ Đường thẳng Gãy\nđến Log-Linear & Partial Pooling",
            "3 can thiệp liên tiếp giúp mô hình dự đoán chuẩn xác",
            hold=2.0,
        )

        mark("s1")
        c = cap("1. Giá kim cương tăng theo hàm mũ của Carat (vừa cong vừa lệch phải!)", 20, RED)
        self.play(FadeIn(c), run_time=0.5)

        rng = np.random.default_rng(406)
        carats = np.linspace(0.3, 2.4, 34)
        prices = 3200 * (carats ** 1.75) * np.exp(rng.normal(0, 0.14, size=len(carats)))

        ax1 = Axes(x_range=[0.2, 2.6, 0.5], y_range=[0, 18000, 4000], x_length=7.4, y_length=4.6,
                   axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.0, 0])
        xl1 = VGroup(*[Text(f"{x:.1f}ct", font=FONT, font_size=14, color=DIM).next_to(ax1.c2p(x, 0), DOWN, buff=0.12) for x in [0.5, 1.0, 1.5, 2.0, 2.5]])
        dots1 = VGroup(*[Dot(ax1.c2p(ct, min(17500, pr)), radius=0.075, color=BLUE) for ct, pr in zip(carats, prices)])
        bad_line = Line(ax1.c2p(0.3, 100), ax1.c2p(2.4, 15500), color=RED, stroke_width=3.5)
        st = para("Đường thẳng thô lệch nặng ở cả kim cương nhỏ lẫn kim cương lớn!\nThử biến đổi cả 2 vế sang Log: log(Price) ~ α + β·log(Carat)!", 19, RED, y=-2.6, w=7.6)

        self.play(Create(ax1), FadeIn(xl1), FadeIn(dots1), Create(bad_line), FadeIn(st), run_time=2.2)
        self.wait(1.8)

        # Act 2: Log-Log linearizes cleanly!
        mark("s2")
        c = swap_cap(self, c, cap("2. Sau Log–Log: Đường cong mũ biến thành ĐƯỜNG THẲNG ĐẸP!", 22, GREEN))
        ax2 = Axes(x_range=[-1.4, 1.0, 0.5], y_range=[5.8, 10.0, 1.0], x_length=7.4, y_length=4.6,
                   axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.0, 0])
        dots2 = VGroup(*[Dot(ax2.c2p(math.log(ct), math.log(pr)), radius=0.075, color=GREEN) for ct, pr in zip(carats, prices)])
        good_line = Line(ax2.c2p(-1.25, math.log(3200) - 1.75 * 1.25), ax2.c2p(0.9, math.log(3200) + 1.75 * 0.9), color=GOLD, stroke_width=4)
        st2 = para("log(Price) thẳng tắp theo log(Carat) với độ dốc β ≈ 1.75!\nNhiễu nhân biến thành nhiễu cộng chuẩn mực quanh đường thẳng!", 19, GREEN, y=-2.6, w=7.6)

        self.play(ReplacementTransform(ax1, ax2), FadeOut(xl1), ReplacementTransform(dots1, dots2),
                  ReplacementTransform(bad_line, good_line), ReplacementTransform(st, st2), run_time=2.5)
        self.wait(2.0)

        # Act 3: Partial Pooling across Cut grades (Fair -> Ideal)
        mark("s3")
        box = RoundedRectangle(width=7.8, height=1.75, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -4.55, 0])
        form = para("3. Thêm cấu trúc nhóm (Cut: Fair / Good / Ideal) bằng Partial Pooling:\nNhóm ít mẫu tự co cụm nhẹ về trung bình chung → Tránh quá khớp!", 19, GOLD, y=-4.55, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
