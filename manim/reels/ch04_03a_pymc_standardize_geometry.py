import json, math, os
import numpy as np
from common import *


class PymcStandardizeGeometry(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 04 · BÀI 4.3",
            "Vì sao PyMC cần Chuẩn hóa Dữ liệu?\nThung lũng Dẹt vs Hình tròn Mượt!",
            "Hình học hậu nghiệm quyết định tốc độ hội tụ MCMC",
            hold=2.0,
        )

        mark("s1")
        c = cap("Không chuẩn hóa x: α và β tương quan cực mạnh → Thung lũng dẹt!", 21, RED)
        self.play(FadeIn(c), run_time=0.5)

        ax_l = Axes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], x_length=3.3, y_length=3.3,
                    axis_config={"color": DIM, "include_tip": False}).move_to([-2.0, 1.4, 0])
        ax_r = Axes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], x_length=3.3, y_length=3.3,
                    axis_config={"color": DIM, "include_tip": False}).move_to([2.0, 1.4, 0])

        lbl_l = para("TRƯỚC chuẩn hóa\n(α, β tương quan −0.98)", 17, RED, x=-2.0, y=3.55, w=3.3)
        lbl_r = para("SAU chuẩn hóa\n(α_z, β_z trực giao!)", 17, GREEN, x=2.0, y=3.55, w=3.3)

        # Left: narrow tilted ellipse + zig-zag slow sampler
        ell_l = VGroup(*[
            Ellipse(width=3.2 * s, height=0.45 * s, color=RED, stroke_width=2.2).rotate(-0.72).move_to(ax_l.c2p(0, 0))
            for s in [0.4, 0.75, 1.1]
        ])
        # Right: clean circles + bold direct HMC jumps
        ell_r = VGroup(*[
            Circle(radius=0.45 * s, color=GREEN, stroke_width=2.2).move_to(ax_r.c2p(0, 0))
            for s in [0.6, 1.1, 1.6]
        ])

        self.play(Create(ax_l), Create(ax_r), FadeIn(lbl_l), FadeIn(lbl_r), FadeIn(ell_l), FadeIn(ell_r), run_time=1.5)

        # Animate zig-zag path on Left vs clean rapid exploration on Right!
        mark("s2")
        rng = np.random.default_rng(403)
        zig_pts = [ax_l.c2p(-1.1 + 0.14 * i, 1.1 - 0.14 * i + (0.18 if i % 2 == 0 else -0.18)) for i in range(16)]
        zig_path = VMobject(color=GOLD, stroke_width=3).set_points_as_corners(zig_pts)

        # Orthogonal samples on right
        ang = np.linspace(0, 3.8 * math.pi, 16)
        rad = np.linspace(0.2, 0.9, 16)
        r_pts = [ax_r.c2p(r * math.cos(a), r * math.sin(a)) for r, a in zip(rad, ang)]
        r_path = VMobject(color=BLUE, stroke_width=3).set_points_smoothly(r_pts)
        r_dots = VGroup(*[Dot(p, radius=0.06, color=GOLD) for p in r_pts])

        st = para("Bên TRÁI: Bộ lấy mẫu mắc kẹt trong hẻm núi chéo — ESS thấp, R̂ cao!\nBên PHẢI: Hậu nghiệm tròn đều → NUTS/PyMC chạy vù vù với ESS cực cao!", 19, WHITE, y=-1.6, w=7.6)
        self.play(Create(zig_path), Create(r_path), LaggedStart(*[FadeIn(d) for d in r_dots], lag_ratio=0.1), FadeIn(st), run_time=4.5)
        self.wait(1.8)

        # Act 3: PyMC 5-line workflow box
        mark("s3")
        box = RoundedRectangle(width=7.8, height=2.2, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -4.4, 0])
        form = para("Quy trình PyMC 4 bước:\n1. Chuẩn hóa Z-score  →  2. Đặt Prior yếu (α, β, σ)\n3. pm.sample() (NUTS)  →  4. Kiểm tra R̂ ≤ 1.01, ESS > 400 & quy đổi ngược!", 19, GOLD, y=-4.4, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
