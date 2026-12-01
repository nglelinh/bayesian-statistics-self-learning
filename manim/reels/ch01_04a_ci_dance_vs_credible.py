import json, math, os
import numpy as np
from common import *


def beta_pdf(x, a, b):
    x = min(0.995, max(0.005, x))
    lb = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    return min(5.0, math.exp((a - 1) * math.log(x) + (b - 1) * math.log(1 - x) - lb))


class CiDanceVsCredible(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 01 · BÀI 1.4 (VIDEO 1/2)",
            "Điệu nhảy 20 Khoảng Tin cậy (CI)\nvs Khoảng Đáng tin Bayes (Credible)",
            "Một bên là tần suất lặp mẫu — Một bên là xác suất trực tiếp",
            hold=2.0,
        )

        # Scene 1: Frequentist 20 repeated 95% CIs jumping around fixed theta_true = 0.70!
        mark("s1")
        c = cap("Frequentist: 20 lần lấy mẫu lặp lại → 20 khoảng CI nhảy múa!", 23, BLUE)
        self.play(FadeIn(c), run_time=0.5)

        ax_top = NumberLine(x_range=[0.2, 1.0, 0.2], length=7.2, color=DIM, include_numbers=False).move_to([0, -2.15, 0])
        xl = VGroup(*[Text(f"{x:.1f}", font=FONT, font_size=16, color=DIM).next_to(ax_top.n2p(x), DOWN, buff=0.12) for x in [0.2, 0.4, 0.6, 0.8, 1.0]])
        true_x = ax_top.n2p(0.70)[0]
        true_line = DashedLine([true_x, 4.3, 0], [true_x, -2.15, 0], color=GOLD, stroke_width=3.5)
        true_lbl = Text("θ thật = 0.70 (cố định)", font=FONT, font_size=18, color=GOLD).next_to(true_line, UP, buff=0.1)
        st = para("Mỗi mẫu n = 25 tạo ra 1 khoảng 95% CI khác nhau.\nXanh = chứa θ thật (19/20 = 95%)  |  Đỏ = TRƯỢT hoàn toàn (1/20)!", 19, WHITE, y=-3.45, w=7.6)

        self.play(Create(ax_top), FadeIn(xl), Create(true_line), FadeIn(true_lbl), FadeIn(st), run_time=1.2)

        rng = np.random.default_rng(42)
        ci_lines = VGroup()
        # Craft 19 hits + 1 clear miss at row 13 for crisp pedagogy
        for row in range(20):
            y = 4.0 - row * 0.30
            if row == 13:
                phat = 0.44
            else:
                k = int(rng.binomial(25, 0.70))
                phat = max(0.56, min(0.84, k / 25.0))
            se = math.sqrt(phat * (1 - phat) / 25.0)
            lo = max(0.22, phat - 1.96 * se)
            hi = min(0.98, phat + 1.96 * se)
            hit = (lo <= 0.70 <= hi)
            col = GREEN if hit else RED
            seg = Line([ax_top.n2p(lo)[0], y, 0], [ax_top.n2p(hi)[0], y, 0], color=col, stroke_width=4 if not hit else 3)
            dot = Dot([ax_top.n2p(phat)[0], y, 0], radius=0.055, color=col)
            ci_lines.add(VGroup(seg, dot))

        self.play(LaggedStart(*[FadeIn(seg, shift=RIGHT*0.2) for seg in ci_lines], lag_ratio=0.14), run_time=3.8)
        self.wait(1.8)

        # Scene 2: Bayesian Credible Interval — ONE fixed dataset, 95% probability directly on θ!
        mark("s2")
        wipe(self, keep=[c], rt=0.5)
        c = swap_cap(self, c, cap("Bayesian: Dữ liệu cố định → 95% xác suất θ nằm trong khoảng!", 23, GREEN))

        ax = Axes(x_range=[0.2, 1.0, 0.2], y_range=[0, 4.8, 1.0], x_length=7.4, y_length=5.0,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl2 = VGroup(*[Text(f"{x:.1f}", font=FONT, font_size=16, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.14) for x in [0.2, 0.4, 0.6, 0.8, 1.0]])
        xs = np.linspace(0.21, 0.99, 120)
        pts = [ax.c2p(x, beta_pdf(x, 19, 9)) for x in xs]
        curve = VMobject(color=BLUE, stroke_width=4.5).set_points_smoothly(pts)

        # 95% Credible Interval for Beta(19, 9) is approximately [0.50, 0.83]
        xs_ci = np.linspace(0.50, 0.83, 80)
        pts_ci = [ax.c2p(x, beta_pdf(x, 19, 9)) for x in xs_ci]
        shade = Polygon(ax.c2p(0.50, 0), *pts_ci, ax.c2p(0.83, 0), color=GREEN, fill_color=GREEN, fill_opacity=0.40, stroke_width=2)
        lbl_95 = Text("95% diện tích\n[0.50, 0.83]", font=FONT, font_size=22, color=WHITE).move_to(ax.c2p(0.67, 1.4))

        b_desc = para("Từ ĐÚNG dữ liệu ta đang có (17/25 thành công + Prior Beta(2,2)):\nTa được phép nói thẳng: 'Có 95% xác suất θ thật nằm trong [0.50, 0.83]!'", 20, GREEN, y=-3.2, w=7.6)
        self.play(Create(ax), FadeIn(xl2), Create(curve), run_time=1.4)
        self.play(FadeIn(shade), FadeIn(lbl_95), FadeIn(b_desc), run_time=1.6)
        self.wait(1.8)

        box = RoundedRectangle(width=7.8, height=1.45, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.2, 0])
        form = para("CI (Frequentist): Khoảng chạy ngẫu nhiên qua nhiều lần lặp thí nghiệm.\nCredible Interval (Bayes): Trả lời trực tiếp độ tin cậy cho θ từ dữ liệu hiện tại!", 19, GOLD, y=-5.2, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
