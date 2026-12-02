import json, math, os
import numpy as np
from common import *


class BiasVarianceUCurve(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 07 · BÀI 7.2",
            "Đánh đổi Bias – Variance:\nĐường cong Chữ U & Điểm Vàng Tối ưu!",
            "MSE = Bias² + Variance + Nhiễu không thể giảm",
            hold=2.0,
        )

        mark("s1")
        c = cap("Kéo độ phức tạp mô hình từ 1 (Quá đơn giản) → 10 (Quá khớp)!", 22, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        comp_tr = ValueTracker(1.2)
        ax = Axes(x_range=[1, 10, 1], y_range=[0, 10, 2], x_length=7.4, y_length=5.0,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = Text("Độ phức tạp mô hình (bậc đa thức / 1/λ)", font=FONT, font_size=15, color=DIM).next_to(ax, DOWN, buff=0.14)

        bias2 = lambda d: 7.5 * math.exp(-0.48 * (d - 1.0))
        var_f = lambda d: 0.25 * math.exp(0.36 * (d - 1.0))
        irr = lambda d: 1.0
        tot_f = lambda d: bias2(d) + var_f(d) + irr(d)

        c_bias = ax.plot(bias2, x_range=[1, 10], color=BLUE, stroke_width=3.5)
        c_var = ax.plot(var_f, x_range=[1, 9.8], color=RED, stroke_width=3.5)
        c_tot = ax.plot(tot_f, x_range=[1, 9.8], color=GOLD, stroke_width=4.8)

        def dyn_cursor():
            d = comp_tr.get_value()
            pt = Dot(ax.c2p(d, min(9.8, tot_f(d))), radius=0.14, color=GREEN)
            vl = DashedLine(ax.c2p(d, 0), ax.c2p(d, min(9.8, tot_f(d))), color=GREEN, stroke_width=2.5)
            return VGroup(vl, pt)

        def dyn_txt():
            d = comp_tr.get_value()
            b, v, t = bias2(d), var_f(d), tot_f(d)
            zone = "THIẾU KHỚP (Bias cao!)" if d < 3.5 else ("VÙNG TỐI ƯU (Cân bằng đẹp!)" if d < 6.2 else "QUÁ KHỚP (Variance nổ tung!)")
            col = BLUE if d < 3.5 else (GREEN if d < 6.2 else RED)
            return para(f"Độ phức tạp = {d:.1f}  |  Bias² = {b:.1f}  |  Var = {v:.1f}  |  Tổng = {t:.1f}\n{zone}", 19, col, y=-3.0, w=7.6)

        live_c = always_redraw(dyn_cursor)
        live_t = always_redraw(dyn_txt)

        self.play(Create(ax), FadeIn(xl), Create(c_bias), Create(c_var), Create(c_tot), FadeIn(live_c), FadeIn(live_t), run_time=2.0)
        self.wait(0.8)
        self.play(comp_tr.animate.set_value(5.0), run_time=3.5, rate_func=smooth)
        self.wait(1.2)
        self.play(comp_tr.animate.set_value(9.3), run_time=3.5, rate_func=smooth)
        self.wait(1.0)
        self.play(comp_tr.animate.set_value(5.0), run_time=2.2, rate_func=smooth)

        box = RoundedRectangle(width=7.8, height=1.45, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.05, 0])
        form = para("Xanh = Bias² giảm dần  |  Đỏ = Variance tăng vọt  |  Vàng = Tổng sai số chữ U\nCách Bayes: Dùng Prior yếu + Lấy trung bình hậu nghiệm để giảm cả Variance!", 18, GOLD, y=-5.05, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
