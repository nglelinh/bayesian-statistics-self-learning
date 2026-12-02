import json, math, os
import numpy as np
from common import *


class RegressionPosteriorLines(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 04 · BÀI 4.1",
            "Hồi quy Tuyến tính Bayes:\nKhông phải 1 Đường — Mà cả Bó Đường!",
            "OLS cho 1 đường duy nhất · Bayes cho cả phân phối bất định",
            hold=2.0,
        )

        # Data: height (centered x in [-2, 2]) vs weight y in [45, 85]
        rng = np.random.default_rng(401)
        xs_d = np.array([-1.8, -1.3, -0.9, -0.4, 0.1, 0.5, 1.0, 1.5, 1.9])
        ys_d = 65.0 + 6.5 * xs_d + rng.normal(0, 2.8, size=len(xs_d))

        mark("s1")
        c = cap("OLS chỉ vẽ 1 đường thẳng — Hồi quy Bayes vẽ cả BÓ ĐƯỜNG!", 22, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        ax = Axes(x_range=[-2.4, 2.4, 1], y_range=[45, 88, 10], x_length=7.4, y_length=5.0,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"{168 + int(x*6)}", font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, 45), DOWN, buff=0.12) for x in [-2, -1, 0, 1, 2]])
        dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.10, color=WHITE) for x, y in zip(xs_d, ys_d)])
        ols_line = Line(ax.c2p(-2.2, 65 - 6.5 * 2.2), ax.c2p(2.2, 65 + 6.5 * 2.2), color=RED, stroke_width=4)
        st = para("OLS: Chỉ trả về 1 đường duy nhất α̂ = 65, β̂ = 6.5.\nNhưng với ít dữ liệu, đường thẳng thật có thể xoay nhẹ quanh đây!", 19, RED, y=-2.85, w=7.6)

        self.play(Create(ax), FadeIn(xl), LaggedStart(*[FadeIn(d, scale=1.4) for d in dots], lag_ratio=0.08), run_time=1.8)
        self.play(Create(ols_line), FadeIn(st), run_time=1.4)
        self.wait(1.6)

        # Act 2: Draw 25 posterior plausible lines + 95% credible band + prediction interval!
        mark("s2")
        c = swap_cap(self, c, cap("Bó 25 đường hậu nghiệm + Hai tầng Bất định (đường vs điểm mới)", 20, BLUE))
        post_lines = VGroup()
        for _ in range(25):
            a_s = 65.0 + rng.normal(0, 1.3)
            b_s = 6.5 + rng.normal(0, 1.1)
            l = Line(ax.c2p(-2.2, a_s - b_s * 2.2), ax.c2p(2.2, a_s + b_s * 2.2), color=BLUE, stroke_width=2.0, stroke_opacity=0.35)
            post_lines.add(l)

        st2 = para("Mỗi đường xanh là 1 cặp (α, β) hợp lý rút từ Hậu nghiệm!\nVùng bó hẹp ở giữa (nơi nhiều dữ liệu) và loe rộng ở hai đầu!", 19, BLUE, y=-2.85, w=7.6)
        self.play(LaggedStart(*[Create(l) for l in post_lines], lag_ratio=0.08), ReplacementTransform(st, st2), run_time=3.2)
        st = st2
        self.wait(1.6)

        # Act 3: Highlight x = 175 cm (x_c = +1.2) — two layers of uncertainty!
        mark("s3")
        vline = DashedLine(ax.c2p(1.2, 45), ax.c2p(1.2, 87), color=GOLD, stroke_width=2.8)
        mu_bar = Line(ax.c2p(1.2, 71.0), ax.c2p(1.2, 74.6), color=GREEN, stroke_width=10)
        pred_bar = Line(ax.c2p(1.2, 66.5), ax.c2p(1.2, 79.1), color=GOLD, stroke_width=5)
        st3 = para("Tại chiều cao 175 cm:\n• Thanh XANH: Bất định của đường trung bình μ\n• Thanh VÀNG: Khoảng dự đoán cá nhân (cộng thêm nhiễu σ quanh đường!)", 18, GOLD, y=-2.85, w=7.6)
        self.play(Create(vline), Create(pred_bar), Create(mu_bar), ReplacementTransform(st, st3), run_time=2.2)
        self.wait(1.8)

        box = RoundedRectangle(width=7.8, height=1.45, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("Mô hình sinh:  yᵢ ~ Normal(α + β·xᵢ,  σ)\nHồi quy Bayes trả về TOÀN BỘ phân phối cho (α, β, σ) và dự báo trung thực!", 19, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
