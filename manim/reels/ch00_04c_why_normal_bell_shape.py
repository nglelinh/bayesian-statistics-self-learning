import json, math, os
import numpy as np
from common import *


class WhyNormalBellShape(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 00 · BÀI 0.4 (VIDEO 3/3)",
            "Vì sao Tự nhiên chuộng Hình Chuông?\nXúc xắc, Bảng Galton & Độ rộng σ",
            "Khi nhiều yếu tố nhỏ độc lập cộng lại với nhau",
            hold=2.0,
        )

        # =====================================================================
        # SCENE 1: Exact sum of N dice morphing: Flat -> Triangle -> Bell!
        # =====================================================================
        mark("s1")
        c = cap("Cộng nhiều nguồn ngẫu nhiên → Hình chuông tự lộ diện!", 26, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        def dice_sum_pmf(n_dice):
            dist = {0: 1.0}
            for _ in range(n_dice):
                nxt = {}
                for s, p in dist.items():
                    for face in range(1, 7):
                        nxt[s + face] = nxt.get(s + face, 0.0) + p / 6.0
                dist = nxt
            xs = sorted(dist.keys())
            ps = [dist[x] for x in xs]
            # Normalize to standardized z-score density for direct overlay
            mu = 3.5 * n_dice
            sd = math.sqrt(n_dice * 35.0 / 12.0)
            zs = [(x - mu) / sd for x in xs]
            dens = [p * sd for p in ps]
            return zs, dens, xs, ps

        axes = Axes(x_range=[-3.5, 3.5, 1], y_range=[0, 0.50, 0.1], x_length=7.6, y_length=5.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        z_lbls = VGroup(*[Text(f"{z:+d}σ" if z != 0 else "0", font=FONT, font_size=17, color=DIM).next_to(axes.c2p(z, 0), DOWN, buff=0.14) for z in range(-3, 4)])
        norm_curve = axes.plot(lambda z: math.exp(-0.5 * z * z) / math.sqrt(2 * math.pi), x_range=[-3.4, 3.4], color=GOLD, stroke_width=4)

        self.play(Create(axes), FadeIn(z_lbls), run_time=1.0)

        stages = [
            (1, BLUE, "N = 1 viên xúc xắc: PHẲNG LÌ (Phân phối Đều)\nMọi mặt 1..6 có xác suất bằng nhau 1/6 — chưa hề có hình chuông!"),
            (2, GREEN, "N = 2 viên xúc xắc: HÌNH TAM GIÁC!\nTổng 7 có 6 cách (1+6, 2+5...), còn tổng 2 chỉ có 1 cách (1+1)!"),
            (4, RED, "N = 4 viên xúc xắc: ĐỈNH TRÒN & ĐUÔI MỀM!\nCực trị hiếm dần vì khó để cả 4 viên cùng ra mặt 6!"),
            (12, GOLD, "N = 12 viên xúc xắc: KHỚP KHÍT ĐƯỜNG CHUÔNG NORMAL!\nChiều cao, sai số cảm biến... đều là tổng hàng chục yếu tố nhỏ!"),
        ]

        prev_bars = None
        prev_txt = None
        for idx, (nd, col, desc) in enumerate(stages):
            zs, dens, xs, ps = dice_sum_pmf(nd)
            dz = (zs[1] - zs[0]) if len(zs) > 1 else 0.6
            bw = min(0.75, max(0.08, dz * (7.6 / 7.0) * 0.88))
            bars = VGroup(*[
                Rectangle(width=bw, height=max(0.02, d * (5.2 / 0.50)), color=col, fill_color=col, fill_opacity=0.72, stroke_width=1.2)
                .move_to(axes.c2p(z, 0) + UP * (max(0.02, d * (5.2 / 0.50)) / 2))
                for z, d in zip(zs, dens)
            ])
            txt = para(desc, 21, col, y=-3.2, w=7.6)
            if prev_bars is None:
                self.play(LaggedStart(*[FadeIn(b, shift=UP*0.2) for b in bars], lag_ratio=0.1), FadeIn(txt), run_time=1.6)
            else:
                self.play(ReplacementTransform(prev_bars, bars), ReplacementTransform(prev_txt, txt), run_time=1.8)
            prev_bars, prev_txt = bars, txt
            if idx == 3:
                self.play(Create(norm_curve), run_time=1.6)
            self.wait(1.8)

        # =====================================================================
        # SCENE 2: Live Galton Pegboard — real bouncing balls building the bell!
        # =====================================================================
        mark("s2")
        wipe(self, keep=[c], rt=0.5)
        c = swap_cap(self, c, cap("Bảng Galton: Viên bi nảy qua 6 hàng chốt → Hình Chuông!", 25, GREEN))

        rows = 6
        dx, dy = 0.88, 0.72
        top_y = 4.3
        pegs = VGroup()
        for r in range(rows):
            y = top_y - r * dy
            for j in range(r + 1):
                x = (j - r / 2.0) * dx
                pegs.add(Dot([x, y, 0], radius=0.075, color=WHITE))

        bin_y = top_y - rows * dy - 0.35
        bin_walls = VGroup(*[
            Line([(j - (rows + 1) / 2.0) * dx, bin_y, 0], [(j - (rows + 1) / 2.0) * dx, -4.6, 0], color=DIM, stroke_width=2)
            for j in range(rows + 2)
        ])
        floor = Line([-(rows + 1) / 2.0 * dx, -4.6, 0], [(rows + 1) / 2.0 * dx, -4.6, 0], color=DIM, stroke_width=3)
        g_note = para("Mỗi chốt là 1 cú rẽ 50/50 (trái/phải). Để rơi vào rìa ngoài phải rẽ cùng hướng 6 lần liên tiếp!", 20, WHITE, y=-5.45, w=7.6)

        self.play(FadeIn(pegs), Create(bin_walls), Create(floor), FadeIn(g_note), run_time=1.2)

        rng = np.random.default_rng(123)
        bin_counts = [0] * (rows + 1)

        # Drop 10 individual balls bouncing realistically down the pegs, then 26 fast balls!
        for b_i in range(10):
            dirs = rng.choice([-1, 1], size=rows)
            path_pts = [[0, top_y + 0.55, 0]]
            cx = 0.0
            for r in range(rows):
                cx += dirs[r] * (dx / 2.0)
                path_pts.append([cx, top_y - r * dy - dy * 0.5, 0])
            b_idx = int(sum(1 for d in dirs if d == 1))
            land_x = (b_idx - rows / 2.0) * dx
            land_y = -4.42 + bin_counts[b_idx] * 0.28
            bin_counts[b_idx] += 1
            path_pts.append([land_x, land_y, 0])

            ball = Dot(path_pts[0], radius=0.12, color=GOLD)
            path_mob = VMobject().set_points_as_corners(path_pts)
            self.play(MoveAlongPath(ball, path_mob), run_time=0.85, rate_func=rate_functions.ease_in_quad)
            ball.set_color(BLUE)

        # Fast wave of 28 more balls (4 at a time)
        for wave in range(7):
            wave_anims = []
            for _ in range(4):
                dirs = rng.choice([-1, 1], size=rows)
                b_idx = int(sum(1 for d in dirs if d == 1))
                if bin_counts[b_idx] >= 14:
                    continue
                path_pts = [[0, top_y + 0.55, 0]]
                cx = 0.0
                for r in range(rows):
                    cx += dirs[r] * (dx / 2.0)
                    path_pts.append([cx, top_y - r * dy - dy * 0.5, 0])
                land_x = (b_idx - rows / 2.0) * dx
                land_y = -4.42 + bin_counts[b_idx] * 0.28
                bin_counts[b_idx] += 1
                path_pts.append([land_x, land_y, 0])
                ball = Dot(path_pts[0], radius=0.12, color=BLUE)
                wave_anims.append(MoveAlongPath(ball, VMobject().set_points_as_corners(path_pts)))
            if wave_anims:
                self.play(*wave_anims, run_time=0.65, rate_func=rate_functions.ease_in_quad)

        self.wait(1.5)

        # =====================================================================
        # SCENE 3: Live ValueTracker for μ and σ (preserving area = 1!)
        # =====================================================================
        mark("s3")
        wipe(self, keep=[c], rt=0.5)
        c = swap_cap(self, c, cap("Đổi tâm μ & độ rộng σ: Diện tích luôn bằng đúng 1!", 26, BLUE))

        mu_tr = ValueTracker(0.0)
        sd_tr = ValueTracker(1.0)
        ax_n = Axes(x_range=[-5, 5, 1], y_range=[0, 0.95, 0.2], x_length=7.6, y_length=5.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        nx_lbls = VGroup(*[Text(str(x), font=FONT, font_size=17, color=DIM).next_to(ax_n.c2p(x, 0), DOWN, buff=0.14) for x in range(-4, 5, 2)])

        def dyn_norm():
            mu, sd = mu_tr.get_value(), sd_tr.get_value()
            xs = np.linspace(-4.9, 4.9, 140)
            pts = [ax_n.c2p(x, min(0.92, math.exp(-0.5 * ((x - mu) / sd) ** 2) / (sd * math.sqrt(2 * math.pi)))) for x in xs]
            curve = VMobject(color=BLUE, stroke_width=4.5).set_points_smoothly(pts)
            area_pts = [ax_n.c2p(xs[0], 0)] + pts + [ax_n.c2p(xs[-1], 0)]
            fill = Polygon(*area_pts, color=BLUE, fill_color=BLUE, fill_opacity=0.28, stroke_width=0)
            # Inflection markers at mu +- sd
            y_inf = math.exp(-0.5) / (sd * math.sqrt(2 * math.pi))
            d_l = Dot(ax_n.c2p(max(-4.9, mu - sd), min(0.92, y_inf)), radius=0.09, color=GOLD)
            d_r = Dot(ax_n.c2p(min(4.9, mu + sd), min(0.92, y_inf)), radius=0.09, color=GOLD)
            return VGroup(fill, curve, d_l, d_r)

        def dyn_n_txt():
            mu, sd = mu_tr.get_value(), sd_tr.get_value()
            pk = 1.0 / (sd * math.sqrt(2 * math.pi))
            return para(f"μ = {mu:+.1f}  |  σ = {sd:.2f}  |  Chiều cao đỉnh = {pk:.2f}\nσ nhỏ → đỉnh vọt cao;  σ lớn → chuông dẹt ra để giữ Diện tích = 1!", 20, GOLD, y=-3.2, w=7.6)

        live_n = always_redraw(dyn_norm)
        live_nt = always_redraw(dyn_n_txt)

        self.play(Create(ax_n), FadeIn(nx_lbls), FadeIn(live_n), FadeIn(live_nt), run_time=1.0)
        self.play(mu_tr.animate.set_value(1.8), run_time=2.4, rate_func=smooth)
        self.play(mu_tr.animate.set_value(-1.5), run_time=2.6, rate_func=smooth)
        self.play(mu_tr.animate.set_value(0.0), sd_tr.animate.set_value(0.5), run_time=3.0, rate_func=smooth)
        self.wait(1.0)
        self.play(sd_tr.animate.set_value(2.0), run_time=3.2, rate_func=smooth)
        self.wait(1.0)
        self.play(sd_tr.animate.set_value(1.0), run_time=2.2, rate_func=smooth)

        box = RoundedRectangle(width=7.8, height=1.35, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.2, 0])
        form = para("Normal(μ, σ²): f(x) = (1 / σ√2π) · exp(−(x − μ)² / 2σ²)\n2 chấm vàng = điểm uốn tại μ ± σ (quy tắc 68–95–99.7%)", 20, GOLD, y=-5.2, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.2)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
