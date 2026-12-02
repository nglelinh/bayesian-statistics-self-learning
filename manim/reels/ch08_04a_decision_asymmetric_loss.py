import json, math, os
import numpy as np
from common import *


class DecisionAsymmetricLoss(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 08 · BÀI 8.4",
            "Lý thuyết Quyết định Bayes:\nNgưỡng Tối ưu khi Chi phí Bất đối xứng!",
            "Bảo trì phòng ngừa · Y khoa · Cực tiểu hóa Tổn thất Kỳ vọng",
            hold=2.0,
        )

        mark("s1")
        c = cap("Bảo trì Máy chủ: Sửa trước mất 10 triệu — Để sập mất 100 triệu!", 21, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        p_tr = ValueTracker(0.02)
        ax = Axes(x_range=[0, 0.5, 0.1], y_range=[0, 50, 10], x_length=7.4, y_length=4.6,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"{int(x*100)}%", font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.12) for x in [0.0, 0.1, 0.2, 0.3, 0.4, 0.5]])

        # Action A (Bảo trì ngay): Constant expected loss = 10 tr
        l_fix = Line(ax.c2p(0, 10), ax.c2p(0.5, 10), color=GREEN, stroke_width=4)
        # Action B (Không làm gì): Expected loss = 100 * p
        l_wait = Line(ax.c2p(0, 0), ax.c2p(0.5, 50), color=RED, stroke_width=4)
        thr_dot = Dot(ax.c2p(0.10, 10), radius=0.14, color=GOLD)
        thr_lbl = Text("Ngưỡng p* = 10/100 = 10%", font=FONT, font_size=17, color=GOLD).next_to(thr_dot, UP, buff=0.15).shift(RIGHT * 1.1)

        def dyn_probe():
            p = p_tr.get_value()
            return DashedLine(ax.c2p(p, 0), ax.c2p(p, 45), color=BLUE, stroke_width=3)

        def dyn_txt():
            p = p_tr.get_value()
            e_wait = 100.0 * p
            act = "BỎ QUA (100×p < 10 tr)" if p < 0.10 else "BẢO TRÌ NGAY! (Rẻ hơn để sập!)"
            col = BLUE if p < 0.10 else GREEN
            return para(f"Xác suất máy sắp hỏng p = {p*100:.0f}%  |  Kỳ vọng lỗ nếu chờ = {e_wait:.1f} triệu\nQuyết định tối ưu: {act}", 19, col, y=-2.85, w=7.6)

        live_p = always_redraw(dyn_probe)
        live_t = always_redraw(dyn_txt)

        self.play(Create(ax), FadeIn(xl), Create(l_fix), Create(l_wait), FadeIn(thr_dot), FadeIn(thr_lbl), FadeIn(live_p), FadeIn(live_t), run_time=1.8)
        self.play(p_tr.animate.set_value(0.25), run_time=4.5, rate_func=smooth)
        self.wait(1.8)

        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("Hành động tối ưu:  a* = argminₐ  ∑ Loss(a, θ⁽ˢ⁾) / S\nChỉ cần 10% rủi ro sập máy là ĐÃ ĐỦ để hành động — không cần chờ > 50%!", 18, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
