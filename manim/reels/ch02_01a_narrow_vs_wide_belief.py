import json, math, os
import numpy as np
from common import *


def beta_pdf(x, a, b):
    x = min(0.995, max(0.005, x))
    lb = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    return min(20.0, math.exp((a - 1) * math.log(x) + (b - 1) * math.log(1 - x) - lb))


class NarrowVsWideBelief(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 02 · BÀI 2.1",
            "Cùng Trung bình 25%:\nNhưng Mức độ Chắc chắn Khác hẳn!",
            "Vì sao 1 con số điểm không bao giờ đủ trong Thống kê Bayes",
            hold=2.0,
        )

        mark("s1")
        c = cap("Hai chiến dịch đều có tỷ lệ chuyển đổi 25% — Nên tin bên nào?", 23, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        n_tr = ValueTracker(20.0)
        ax = Axes(x_range=[0, 0.7, 0.1], y_range=[0, 19.5, 4], x_length=7.4, y_length=5.2,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"{int(x*100)}%", font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.14) for x in [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]])
        mean_l = DashedLine(ax.c2p(0.25, 0), ax.c2p(0.25, 19.0), color=GOLD, stroke_width=2.5)
        mean_t = Text("Trung bình = 25%", font=FONT, font_size=17, color=GOLD).next_to(mean_l, UP, buff=0.06)
        xs = np.linspace(0.01, 0.69, 150)

        def dyn_dist():
            n = n_tr.get_value()
            a, b = 0.25 * n, 0.75 * n
            pts = [ax.c2p(x, beta_pdf(x, a, b)) for x in xs]
            col = RED if n < 60 else (BLUE if n < 200 else GREEN)
            cur = VMobject(color=col, stroke_width=4.5).set_points_smoothly(pts)
            fl = Polygon(ax.c2p(xs[0], 0), *pts, ax.c2p(xs[-1], 0), color=col, fill_color=col, fill_opacity=0.30, stroke_width=0)
            return VGroup(fl, cur)

        def dyn_info():
            n = n_tr.get_value()
            sd = math.sqrt(0.25 * 0.75 / (n + 1))
            lo, hi = max(0, 0.25 - 1.96 * sd), min(1, 0.25 + 1.96 * sd)
            col = RED if n < 60 else (BLUE if n < 200 else GREEN)
            tag = "RỘNG → Rất mơ hồ, cần thêm dữ liệu!" if n < 60 else ("VỪA → Bắt đầu định hình vùng 25%" if n < 200 else "HẸP SẮC NÉT → Đủ tự tin ra quyết định ngay!")
            return para(f"Cỡ mẫu n = {int(round(n))}  |  SD = {sd*100:.1f}%  |  95% CI: [{lo*100:.0f}%, {hi*100:.0f}%]\n{tag}", 20, col, y=-3.05, w=7.6)

        live_d = always_redraw(dyn_dist)
        live_i = always_redraw(dyn_info)

        self.play(Create(ax), FadeIn(xl), Create(mean_l), FadeIn(mean_t), FadeIn(live_d), FadeIn(live_i), run_time=1.3)
        self.wait(1.4)
        self.play(n_tr.animate.set_value(120.0), run_time=3.0, rate_func=smooth)
        self.wait(1.0)
        self.play(n_tr.animate.set_value(400.0), run_time=3.5, rate_func=smooth)
        self.wait(1.4)

        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.1, 0])
        form = para("Phân phối = 'Bản đồ Niềm tin' trọn vẹn (Trung tâm + Độ rộng + Độ lệch + Đuôi)!\nNếu chỉ báo cáo '25%', bạn đã vứt bỏ toàn bộ thông tin về rủi ro!", 19, GOLD, y=-5.1, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
