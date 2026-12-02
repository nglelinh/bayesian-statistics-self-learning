import json, math, os
import numpy as np
from common import *


class ResidualPpcDiagnostics(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 04 · BÀI 4.4",
            "Kiểm tra Mô hình (PPC & Phần dư):\nKhớp Đẹp nhưng Vẫn Sai Cấu trúc!",
            "Đọc biểu đồ phần dư phát hiện phi tuyến & phương sai thay đổi",
            hold=2.0,
        )

        mark("s1")
        c = cap("1. Đường thẳng khớp R² = 0.85 — Nhưng Phần dư tố cáo lỗi!", 22, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        rng = np.random.default_rng(404)
        xs = np.linspace(-2.5, 2.5, 28)
        ys_curve = 1.2 + 0.8 * xs + 0.55 * (xs ** 2) + rng.normal(0, 0.35, size=len(xs))
        res_curve = ys_curve - (2.3 + 0.8 * xs)

        ax_top = Axes(x_range=[-3, 3, 1], y_range=[-2, 8, 2], x_length=7.4, y_length=3.1,
                      axis_config={"color": DIM, "include_tip": False}).move_to([0, 2.5, 0])
        ax_bot = Axes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], x_length=7.4, y_length=3.0,
                      axis_config={"color": DIM, "include_tip": False}).move_to([0, -1.75, 0])
        zero_l = DashedLine(ax_bot.c2p(-3, 0), ax_bot.c2p(3, 0), color=DIM, stroke_width=2)

        dots_t = VGroup(*[Dot(ax_top.c2p(x, y), radius=0.075, color=BLUE) for x, y in zip(xs, ys_curve)])
        line_fit = Line(ax_top.c2p(-2.7, 2.3 - 0.8 * 2.7), ax_top.c2p(2.7, 2.3 + 0.8 * 2.7), color=RED, stroke_width=3.5)
        dots_r = VGroup(*[Dot(ax_bot.c2p(x, max(-2.8, min(2.8, r))), radius=0.075, color=RED) for x, r in zip(xs, res_curve)])
        u_shape = ax_bot.plot(lambda x: 0.55 * (x ** 2) - 1.1, x_range=[-2.5, 2.5], color=GOLD, stroke_width=3)
        st = para("Phần dư tạo hình CHỮ U rõ rệt → Dữ liệu PHI TUYẾN! Cần thêm bậc 2 (x²)!", 19, GOLD, y=-4.4, w=7.6)

        self.play(Create(ax_top), Create(ax_bot), Create(zero_l), FadeIn(dots_t), Create(line_fit), run_time=1.8)
        self.play(FadeIn(dots_r), Create(u_shape), FadeIn(st), run_time=2.0)
        self.wait(2.2)

        # Act 2: Funnel shape (Heteroskedasticity) vs Clean Random Cloud!
        mark("s2")
        c = swap_cap(self, c, cap("2. Hình Phễu loe rộng → Nhiễu tăng theo X (Heteroskedasticity)", 21, RED))
        ys_fun = 2.0 + 1.0 * xs + rng.normal(0, 1.0, size=len(xs)) * (0.2 + 0.45 * (xs + 2.6))
        res_fun = ys_fun - (2.0 + 1.0 * xs)
        dots_t2 = VGroup(*[Dot(ax_top.c2p(x, max(-1.8, min(7.8, y))), radius=0.075, color=BLUE) for x, y in zip(xs, ys_fun)])
        dots_r2 = VGroup(*[Dot(ax_bot.c2p(x, max(-2.8, min(2.8, r))), radius=0.075, color=RED) for x, r in zip(xs, res_fun)])
        fun_top = Line(ax_bot.c2p(-2.6, 0.2), ax_bot.c2p(2.6, 2.5), color=GOLD, stroke_width=2.5)
        fun_bot = Line(ax_bot.c2p(-2.6, -0.2), ax_bot.c2p(2.6, -2.5), color=GOLD, stroke_width=2.5)
        st2 = para("Phần dư loe hình PHỄU → Độ nhiễu σ không cố định! Giải pháp: Biến đổi log(y)!", 19, RED, y=-4.4, w=7.6)

        self.play(FadeOut(u_shape), ReplacementTransform(dots_t, dots_t2), ReplacementTransform(dots_r, dots_r2),
                  Create(fun_top), Create(fun_bot), ReplacementTransform(st, st2), run_time=2.2)
        self.wait(2.2)

        box = RoundedRectangle(width=7.8, height=1.25, corner_radius=0.2, color=GREEN, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.7, 0])
        form = para("Mô hình tốt: Phần dư rải đều ngẫu nhiên quanh 0 + Đường PPC ôm trọn dữ liệu thật!", 18, GREEN, y=-5.7, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
