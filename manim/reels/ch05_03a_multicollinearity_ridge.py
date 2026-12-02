import json, math, os
import numpy as np
from common import *


class MulticollinearityRidge(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 05 · BÀI 5.3",
            "Đa cộng tuyến (Multicollinearity):\nDải Chéo Hậu nghiệm & Tổng β₁ + β₂ Ổn định",
            "Chiều cao chân trái & chân phải: Riêng lẻ bất ổn — Tổng siêu chắc!",
            hold=2.0,
        )

        mark("s1")
        c = cap("Kéo tương quan giữa X₁ và X₂ từ 0.0 → 0.98: Hậu nghiệm biến thành DẢI CHÉO!", 20, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        corr_tr = ValueTracker(0.0)
        ax = Axes(x_range=[-1, 4, 1], y_range=[-1, 4, 1], x_length=5.4, y_length=5.4,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.85, 0])
        xl = Text("β₁ (Chân trái)", font=FONT, font_size=16, color=DIM).next_to(ax, DOWN, buff=0.14)
        yl = Text("β₂ (Chân phải)", font=FONT, font_size=16, color=DIM).next_to(ax, LEFT, buff=0.14)

        def dyn_ell():
            rho = corr_tr.get_value()
            # As rho -> 0.98, major axis along (-1, 1) stretches, minor axis along (1, 1) shrinks!
            maj = 1.1 + 2.4 * rho
            mnr = max(0.22, 1.1 * (1.0 - 0.82 * rho))
            col = GREEN if rho < 0.4 else (GOLD if rho < 0.8 else RED)
            g = VGroup()
            for sc in [0.55, 0.9, 1.25]:
                el = Ellipse(width=maj * sc, height=mnr * sc, color=col, fill_color=col, fill_opacity=0.14, stroke_width=2.5).rotate(-PI / 4).move_to(ax.c2p(1.5, 1.5))
                g.add(el)
            # Sum line beta1 + beta2 = 3.0
            s_line = DashedLine(ax.c2p(-0.3, 3.3), ax.c2p(3.3, -0.3), color=BLUE, stroke_width=2.5)
            g.add(s_line)
            return g

        def dyn_txt():
            rho = corr_tr.get_value()
            col = GREEN if rho < 0.4 else (GOLD if rho < 0.8 else RED)
            return para(f"Tương quan ρ(X₁, X₂) = {rho:.2f}\nMọi cặp trên đường xanh (β₁ + β₂ = 3.0) đều cho CÙNG DỰ BÁO!", 19, col, y=-3.2, w=7.6)

        live_e = always_redraw(dyn_ell)
        live_t = always_redraw(dyn_txt)

        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(live_e), FadeIn(live_t), run_time=1.4)
        self.wait(1.0)
        self.play(corr_tr.animate.set_value(0.96), run_time=4.5, rate_func=smooth)
        self.wait(1.8)

        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.15, 0])
        form = para("Khi 2 biến trùng thông tin: Khoảng tin cậy riêng lẻ của β₁, β₂ phình to,\nnhưng tổng β₁ + β₂ và dự báo ŷ vẫn SIÊU ỔN ĐỊNH! Chọn 1 biến hoặc đặt Prior co cụm.", 18, GOLD, y=-5.15, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
