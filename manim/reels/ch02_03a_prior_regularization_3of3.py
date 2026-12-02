import json, math, os
import numpy as np
from common import *


def beta_pdf(x, a, b):
    x = min(0.995, max(0.005, x))
    lb = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    return min(4.5, math.exp((a - 1) * math.log(x) + (b - 1) * math.log(1 - x) - lb))


class PriorRegularization3Of3(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 02 · BÀI 2.3 (VIDEO 1/2)",
            "Tung 3 lần ra cả 3 Ngửa:\nMLE đoán 100% — Prior cứu thế nào?",
            "Regularization: Hạn chế ước lượng cực đoan khi dữ liệu ít",
            hold=2.0,
        )

        mark("s1")
        c = cap("Dữ liệu ít: Tung 3 lần được 3 Ngửa (k = 3, n = 3)!", 25, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        ax = Axes(x_range=[0, 1, 0.2], y_range=[0, 4.2, 1], x_length=7.4, y_length=5.0,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"{x:.1f}", font=FONT, font_size=16, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.14) for x in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])
        xs = np.linspace(0.01, 0.99, 130)

        # Likelihood theta^3 (scaled to peak 3.6) -> MLE = 1.00!
        l_pts = [ax.c2p(x, 3.6 * (x**3)) for x in xs]
        l_cur = VMobject(color=RED, stroke_width=4.5).set_points_smoothly(l_pts)
        l_fill = Polygon(ax.c2p(xs[0], 0), *l_pts, ax.c2p(xs[-1], 0), color=RED, fill_color=RED, fill_opacity=0.25, stroke_width=0)
        mle_dot = Dot(ax.c2p(1.0, 3.6), radius=0.13, color=RED)
        st = para("Chỉ nhìn Likelihood L(θ) = θ³ → MLE = 3/3 = 1.00 (100% Ngửa)!\nTức là tuyên bố đồng xu KHÔNG BAO GIỜ ra mặt Sấp — quá cực đoan!", 19, RED, y=-2.95, w=7.6)

        self.play(Create(ax), FadeIn(xl), FadeIn(l_fill), Create(l_cur), FadeIn(mle_dot, scale=1.5), FadeIn(st), run_time=2.0)
        self.wait(1.8)

        # Add Weakly Informative Prior Beta(2, 2) -> Posterior Beta(5, 2) (Mean = 5/7 = 0.714!)
        mark("s2")
        c = swap_cap(self, c, cap("Thêm Prior yếu Beta(2, 2) → Posterior kéo về vùng hợp lý 0.71!", 23, GREEN))

        pr_pts = [ax.c2p(x, beta_pdf(x, 2, 2)) for x in xs]
        pr_cur = VMobject(color=BLUE, stroke_width=3.5).set_points_smoothly(pr_pts)
        po_pts = [ax.c2p(x, beta_pdf(x, 5, 2)) for x in xs]
        po_cur = VMobject(color=GOLD, stroke_width=5).set_points_smoothly(po_pts)
        po_fill = Polygon(ax.c2p(xs[0], 0), *po_pts, ax.c2p(xs[-1], 0), color=GOLD, fill_color=GOLD, fill_opacity=0.32, stroke_width=0)
        po_line = DashedLine(ax.c2p(5 / 7, 0), ax.c2p(5 / 7, beta_pdf(5 / 7, 5, 2)), color=GOLD, stroke_width=2.5)
        st2 = para("Prior Beta(2, 2) (xanh) loại bỏ cực đoan θ = 0 & θ = 1.\nPosterior Beta(5, 2) (vàng): E[θ] = 5/7 ≈ 0.71 — vẫn tin thiên Ngửa nhưng còn bất định!", 19, GOLD, y=-2.95, w=7.6)

        self.play(Create(pr_cur), run_time=1.4)
        self.play(FadeIn(po_fill), Create(po_cur), Create(po_line), ReplacementTransform(st, st2), run_time=2.0)
        self.wait(1.8)

        box = RoundedRectangle(width=7.8, height=1.45, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.05, 0])
        form = para("Prior thông tin yếu đóng vai trò điều chuẩn (Regularization):\nBảo vệ mô hình khỏi kết luận 0% hay 100% phi lý khi dữ liệu còn ít!", 19, GOLD, y=-5.05, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
