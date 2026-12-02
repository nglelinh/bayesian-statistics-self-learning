import json, math, os
import numpy as np
from common import *


class OmittedVariableBias(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 05 · BÀI 5.1",
            "Hồi quy Đa biến:\nTại sao Hệ số Đổi dấu khi Thêm biến thứ 2?",
            "Giữ các biến khác cố định & Thiên lệch bỏ sót biến (OVB)",
            hold=2.0,
        )

        mark("s1")
        c = cap("1. Hồi quy đơn: Diện tích (hoặc Tuổi) che mất tác động thật!", 22, RED)
        self.play(FadeIn(c), run_time=0.5)

        # Concrete example: House Price ~ Bedrooms + Area
        # Univariate: Price ~ Bedrooms -> positive slope (+1.2 tỷ/phòng)!
        # Multivariate (controlling for Area!): Bedrooms -> slight negative/zero (-0.2 tỷ) because bigger area drives price!
        ax = Axes(x_range=[1, 5, 1], y_range=[1, 7, 1], x_length=7.4, y_length=4.8,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"{k} PN", font=FONT, font_size=15, color=DIM).next_to(ax.c2p(k, 1), DOWN, buff=0.12) for k in [1, 2, 3, 4, 5]])

        # 3 area tiers (Small=Blue, Med=Gold, Large=Green): within each tier, more bedrooms slightly lowers price per m2!
        pts_all = [
            (1.3, 2.2, BLUE), (2.1, 2.0, BLUE), (2.8, 1.8, BLUE),
            (2.0, 3.8, GOLD), (3.0, 3.6, GOLD), (3.9, 3.4, GOLD),
            (3.1, 5.6, GREEN), (4.0, 5.4, GREEN), (4.7, 5.2, GREEN),
        ]
        dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.12, color=col) for x, y, col in pts_all])
        naive_line = Line(ax.c2p(1.1, 1.8), ax.c2p(4.9, 5.8), color=RED, stroke_width=4)
        st = para("Nếu chỉ nhìn Số phòng ngủ (bỏ qua Diện tích):\nĐường ĐỎ dốc lên mạnh (+1.0 tỷ/phòng) → Tưởng thêm vách ngăn là nhà tăng giá!", 19, RED, y=-2.8, w=7.6)

        self.play(Create(ax), FadeIn(xl), FadeIn(dots), Create(naive_line), FadeIn(st), run_time=2.2)
        self.wait(2.0)

        mark("s2")
        c = swap_cap(self, c, cap("2. Giữ Diện tích cố định (3 đường song song): ĐỘ DỐC ĐẢO CHIỀU!", 21, GREEN))
        l_b = Line(ax.c2p(1.1, 2.25), ax.c2p(3.1, 1.72), color=BLUE, stroke_width=3.5)
        l_g = Line(ax.c2p(1.8, 3.85), ax.c2p(4.1, 3.35), color=GOLD, stroke_width=3.5)
        l_gr = Line(ax.c2p(2.9, 5.65), ax.c2p(4.9, 5.15), color=GREEN, stroke_width=3.5)
        st2 = para("Trong CÙNG diện tích (Xanh / Vàng / Lục): Chia thêm phòng nhỏ lại làm giảm nhẹ giá!\nĐó là sức mạnh của 'Ceteris Paribus — giữ các biến khác cố định'!", 19, GREEN, y=-2.8, w=7.6)

        self.play(FadeOut(naive_line), Create(l_b), Create(l_g), Create(l_gr), ReplacementTransform(st, st2), run_time=2.5)
        self.wait(2.2)

        box = RoundedRectangle(width=7.8, height=1.45, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -4.95, 0])
        form = para("Thiên lệch bỏ sót biến (OVB):  β_đơn = β_thật + γ · Cov(X₁, X₂)/Var(X₁)\nHồi quy đa biến bóc tách đóng góp riêng của từng yếu tố!", 18, GOLD, y=-4.95, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
