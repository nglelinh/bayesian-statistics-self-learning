import json, math, os
import numpy as np
from common import *


class BayesianAbExpectedLoss(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 08 · BÀI 8.5 (WORKFLOW HIỆN ĐẠI)",
            "Quyết định A/B Test bằng Tổn thất Kỳ vọng:\nDừng Thí nghiệm Đúng Lúc!",
            "Expected Loss = E[max(0, θ_A − θ_B)] < Ngưỡng Rủi ro ε",
            hold=2.0,
        )

        mark("s1")
        c = cap("A/B Test thực chiến: Khi nào đủ tự tin tung phiên bản B cho 100% user?", 20, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        rng = np.random.default_rng(805)
        n_tr = ValueTracker(30.0)
        ax = Axes(x_range=[-0.15, 0.25, 0.1], y_range=[0, 14, 4], x_length=7.4, y_length=4.6,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"{x*100:+.0f}%", font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.12) for x in [-0.1, 0.0, 0.1, 0.2]])
        z_l = DashedLine(ax.c2p(0, 0), ax.c2p(0, 13.5), color=WHITE, stroke_width=2.5)
        xs = np.linspace(-0.14, 0.24, 140)

        def dyn_diff():
            n = n_tr.get_value()
            mu = 0.06
            sd = 0.65 / math.sqrt(n)
            pts_g = [ax.c2p(x, min(13.5, math.exp(-0.5 * ((x - mu) / sd) ** 2) / (sd * math.sqrt(2 * math.pi)))) for x in xs if x >= 0]
            pts_r = [ax.c2p(x, min(13.5, math.exp(-0.5 * ((x - mu) / sd) ** 2) / (sd * math.sqrt(2 * math.pi)))) for x in xs if x <= 0]
            g_poly = Polygon(ax.c2p(0, 0), *pts_g, ax.c2p(xs[-1], 0), color=GREEN, fill_color=GREEN, fill_opacity=0.35, stroke_width=0)
            r_poly = Polygon(ax.c2p(xs[0], 0), *pts_r, ax.c2p(0, 0), color=RED, fill_color=RED, fill_opacity=0.45, stroke_width=0)
            all_pts = [ax.c2p(x, min(13.5, math.exp(-0.5 * ((x - mu) / sd) ** 2) / (sd * math.sqrt(2 * math.pi)))) for x in xs]
            cur = VMobject(color=GOLD, stroke_width=4).set_points_smoothly(all_pts)
            return VGroup(g_poly, r_poly, cur)

        def dyn_el():
            n = n_tr.get_value()
            mu = 0.06
            sd = 0.65 / math.sqrt(n)
            # Analytical expected loss of choosing B when A > B: sd * phi(-mu/sd) - mu * Phi(-mu/sd)
            z = -mu / sd
            phi = math.exp(-0.5 * z * z) / math.sqrt(2 * math.pi)
            Phi = 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))
            el = sd * phi + z * sd * Phi
            ok = el < 0.005
            col = GREEN if ok else RED
            msg = f"Số mẫu mỗi nhánh n = {int(round(n))}  |  Expected Loss (chọn nhầm B) = {el*100:.2f}%\n" + ("ĐẠT NGƯỠNG < 0.5% → DỪNG TEST & SHIP B NGAY!" if ok else "Rủi ro vùng ĐỎ còn lớn → Tiếp tục chạy A/B test!")
            return para(msg, 19, col, y=-2.85, w=7.6)

        live_d = always_redraw(dyn_diff)
        live_e = always_redraw(dyn_el)

        self.play(Create(ax), FadeIn(xl), Create(z_l), FadeIn(live_d), FadeIn(live_e), run_time=1.5)
        self.play(n_tr.animate.set_value(420.0), run_time=5.0, rate_func=smooth)
        self.wait(1.8)

        box = RoundedRectangle(width=7.8, height=1.45, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("Bayesian Workflow MLOps hoàn chỉnh:\nSBC kiểm thử → LOO so sánh → Expected Loss chốt quyết định kinh doanh!", 18, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
