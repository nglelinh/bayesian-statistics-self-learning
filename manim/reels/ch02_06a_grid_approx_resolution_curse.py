import json, math, os
import numpy as np
from common import *


def beta_pdf(x, a, b):
    x = min(0.995, max(0.005, x))
    lb = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    return min(4.0, math.exp((a - 1) * math.log(x) + (b - 1) * math.log(1 - x) - lb))


class GridApproxResolutionCurse(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 02 · BÀI 2.6 (XẤP XỈ LƯỚI)",
            "Xấp xỉ Lưới (Grid Approximation):\nTừ 5 Điểm thô đến Lời nguyền Số chiều!",
            "Đẹp mắt với 1–2 tham số — Bùng nổ theo hàm mũ ở nhiều chiều",
            hold=2.0,
        )

        mark("s1")
        c = cap("Chia trục θ thành M điểm: Lưới càng mịn càng khớp Hậu nghiệm thật!", 22, BLUE)
        self.play(FadeIn(c), run_time=0.5)

        ax = Axes(x_range=[0, 1, 0.2], y_range=[0, 3.6, 1], x_length=7.4, y_length=5.0,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"{x:.1f}", font=FONT, font_size=16, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.14) for x in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])
        xs_ex = np.linspace(0.01, 0.99, 140)
        exact_cur = VMobject(color=GOLD, stroke_width=4.5).set_points_smoothly([ax.c2p(x, beta_pdf(x, 7, 4)) for x in xs_ex])

        self.play(Create(ax), FadeIn(xl), Create(exact_cur), run_time=1.2)

        def make_grid_bars(M, col):
            # Proper density-scaled bars so area = 1 matches exact PDF curve!
            grid = np.linspace(0.5 / M, 1.0 - 0.5 / M, M)
            dx = 1.0 / M
            unnorm = np.array([(g**6) * ((1 - g)**3) for g in grid])
            probs = unnorm / np.sum(unnorm)
            dens = probs / dx
            bw = (7.4 / M) * 0.92
            return VGroup(*[
                Rectangle(width=bw, height=max(0.02, min(4.9, d * (5.0 / 3.6))), color=col, fill_color=col, fill_opacity=0.65, stroke_width=1 if M <= 20 else 0.4)
                .move_to(ax.c2p(g, 0) + UP * (max(0.02, min(4.9, d * (5.0 / 3.6))) / 2))
                for g, d in zip(grid, dens)
            ])

        prev_b, prev_t = None, None
        for M, col, desc in [
            (5, RED, "M = 5 điểm lưới (Thô): Các cột bậc thang lệch rõ so với đường vàng!"),
            (15, BLUE, "M = 15 điểm lưới (Vừa): Đã bám rất sát đỉnh và độ rộng hậu nghiệm!"),
            (50, GREEN, "M = 50 điểm lưới (Mịn): Gần như trùng khít hoàn hảo với đường chính xác!"),
        ]:
            bars = make_grid_bars(M, col)
            txt = para(desc, 20, col, y=-3.05, w=7.6)
            if prev_b is None:
                self.play(FadeIn(bars), FadeIn(txt), run_time=1.4)
            else:
                self.play(ReplacementTransform(prev_b, bars), ReplacementTransform(prev_t, txt), run_time=1.8)
            prev_b, prev_t = bars, txt
            self.wait(1.6)

        # Scene 2: Curse of Dimensionality! 1D -> 2D -> 3D -> 10D
        mark("s2")
        wipe(self, keep=[c], rt=0.5)
        c = swap_cap(self, c, cap("Lời nguyền Số chiều: Mỗi chiều chỉ cần 100 điểm thì sao?", 24, RED))

        cards = [
            ("1 tham số (1D)", "100¹ = 100 điểm", "Tức thì (0.001 giây)", GREEN, 3.3),
            ("2 tham số (2D)", "100² = 10.000 điểm", "Rất nhanh (0.05 giây)", BLUE, 1.5),
            ("3 tham số (3D)", "100³ = 1.000.000 điểm", "Bắt đầu chậm dần...", GOLD, -0.3),
            ("5 tham số (5D)", "100⁵ = 10.000.000.000 điểm", "QUÁ TẢI RAM & CPU!", RED, -2.1),
            ("10 tham số (10D)", "100¹⁰ = 10²⁰ điểm", "BẤT KHẢ THI! → Cần MCMC!", RED, -3.9),
        ]
        for dim_s, cnt_s, spd_s, col, y in cards:
            b = RoundedRectangle(width=7.4, height=1.3, corner_radius=0.16, color=col, fill_color=CELL, fill_opacity=0.95).move_to([0, y, 0])
            t = para(f"{dim_s}:  {cnt_s}\n{spd_s}", 20, col, y=y, w=7.0)
            self.play(FadeIn(b, shift=UP*0.25), FadeIn(t), run_time=0.85)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
