import json, math, os
import numpy as np
from common import *


def gamma_pdf(x, k, lam):
    if x <= 0.001:
        return lam if abs(k - 1.0) < 0.05 else 0.0
    log_p = k * math.log(lam) - math.lgamma(k) + (k - 1.0) * math.log(x) - lam * x
    return min(2.2, math.exp(log_p))


class GammaWaitingKEvents(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 00 · BÀI 0.5 (VIDEO 4/4)",
            "Phân phối Gamma(k, λ):\nChờ đủ k sự kiện & Vì sao bắt đầu từ 0?",
            "Tổng của k thời gian chờ Exponential độc lập",
            hold=2.0,
        )

        # =====================================================================
        # SCENE 1: Stacking 3 exponential waits head-to-tail -> Gamma(3, 1)!
        # =====================================================================
        mark("s1")
        c = cap("Ở đâu xuất hiện? Chờ đủ k = 3 đơn hàng liên tiếp!", 27, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        tl = NumberLine(x_range=[0, 8, 1], length=7.4, color=DIM, include_numbers=False).move_to([0, 3.3, 0])
        tl_lbls = VGroup(*[Text(f"{x}h", font=FONT, font_size=16, color=DIM).next_to(tl.n2p(x), DOWN, buff=0.14) for x in range(9)])
        sub = para("Mỗi đơn hàng đến cách nhau theo Exponential(λ = 1 đơn/giờ).\nGhép nối tiếp 3 khoảng chờ T₁ + T₂ + T₃ → tổng thời gian theo Gamma(3, 1)!", 20, WHITE, y=4.55, w=7.6)

        ax = Axes(x_range=[0, 8.5, 1], y_range=[0, 0.42, 0.1], x_length=7.4, y_length=4.2,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, -1.2, 0])
        ax_lbls = VGroup(*[Text(str(x), font=FONT, font_size=16, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.12) for x in range(9)])
        h_bars = VGroup(*[
            Rectangle(width=0.68, height=0.02, color=BLUE, fill_color=BLUE, fill_opacity=0.75)
            .move_to(ax.c2p(0.5 + i, 0) + UP * 0.01) for i in range(8)
        ])
        stat = para("Thử nghiệm: 0 / 48 lượt chờ đủ 3 đơn hàng", 22, GOLD, y=-4.15, w=7.4)

        self.play(Create(tl), FadeIn(tl_lbls), FadeIn(sub), Create(ax), FadeIn(ax_lbls), FadeIn(h_bars), FadeIn(stat), run_time=1.3)

        rng = np.random.default_rng(314)
        counts = [0] * 8
        seg_cols = [GREEN, BLUE, GOLD]

        # First 6 trials: visually stack 3 colored exponential segments on the timeline!
        for tr in range(6):
            waits = rng.exponential(1.0, size=3)
            tot = min(7.9, float(np.sum(waits)))
            segs = VGroup()
            cur = 0.0
            for j, w in enumerate(waits):
                nxt = min(8.0, cur + w)
                line_seg = Line(tl.n2p(cur) + UP * 0.35, tl.n2p(nxt) + UP * 0.35, color=seg_cols[j], stroke_width=8)
                segs.add(line_seg)
                cur = nxt
            end_dot = Dot(tl.n2p(tot) + UP * 0.35, radius=0.13, color=RED)
            self.play(LaggedStart(*[Create(s) for s in segs], lag_ratio=0.7), run_time=0.95)
            self.play(FadeIn(end_dot, scale=1.4), run_time=0.22)

            b_idx = min(7, int(tot))
            counts[b_idx] += 1
            anims = [end_dot.animate.move_to(ax.c2p(b_idx + 0.5, min(0.40, counts[b_idx] / max(tr + 1, 8))))]
            for i in range(8):
                dens = counts[i] / max(tr + 1, 8)
                nh = max(0.02, min(4.1, dens * (4.2 / 0.42)))
                nr = Rectangle(width=0.68, height=nh, color=BLUE, fill_color=BLUE, fill_opacity=0.78).move_to(ax.c2p(0.5 + i, 0) + UP * (nh / 2))
                anims.append(Transform(h_bars[i], nr))
            anims.append(Transform(stat, para(f"Thử nghiệm: {tr+1} / 48  |  T₁+T₂+T₃ = {tot:.2f} giờ", 22, GOLD, y=-4.15, w=7.4)))
            self.play(*anims, run_time=0.5)
            self.remove(segs, end_dot)

        # Next 42 trials in 7 fast bursts of 6
        for step in range(7):
            for _ in range(6):
                tot = float(np.sum(rng.exponential(1.0, size=3)))
                counts[min(7, int(tot))] += 1
            done = 6 + (step + 1) * 6
            anims = [Transform(stat, para(f"Thử nghiệm: {done} / 48 lượt chờ đủ 3 đơn hàng", 22, GOLD, y=-4.15, w=7.4))]
            for i in range(8):
                dens = counts[i] / done
                nh = max(0.02, min(4.1, dens * (4.2 / 0.42)))
                nr = Rectangle(width=0.68, height=nh, color=BLUE, fill_color=BLUE, fill_opacity=0.78).move_to(ax.c2p(0.5 + i, 0) + UP * (nh / 2))
                anims.append(Transform(h_bars[i], nr))
            self.play(*anims, run_time=0.45)

        # Overlay theoretical Gamma(3, 1)
        g_curve = ax.plot(lambda x: gamma_pdf(x, 3.0, 1.0), x_range=[0.01, 8.4], color=GOLD, stroke_width=4.5)
        why_zero = para("Tại t = 0 mật độ bằng ĐÚNG 0: gần như bất khả thi nhận đủ 3 đơn trong 0 giây!\nĐỉnh đạt tại (k−1)/λ = 2.0 giờ; đuôi kéo dài sang phải.", 20, GOLD, y=-5.25, w=7.6)
        self.play(Create(g_curve), FadeIn(why_zero), run_time=1.8)
        self.wait(2.2)

        # =====================================================================
        # SCENE 2: Smooth ValueTracker sweep of shape k = 1.0 → 2.0 → 5.0!
        # =====================================================================
        mark("s2")
        wipe(self, keep=[c], rt=0.5)
        c = swap_cap(self, c, cap("Trượt số sự kiện k từ 1 → 2 → 5: Exponential hóa Chuông!", 25, GREEN))

        k_tr = ValueTracker(1.0)
        ax2 = Axes(x_range=[0, 10, 2], y_range=[0, 1.15, 0.25], x_length=7.6, y_length=5.2,
                   axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        x2_lbls = VGroup(*[Text(str(x), font=FONT, font_size=17, color=DIM).next_to(ax2.c2p(x, 0), DOWN, buff=0.14) for x in range(0, 11, 2)])

        def dyn_gamma():
            kv = k_tr.get_value()
            xs = np.linspace(0.01, 9.9, 140)
            pts = [ax2.c2p(x, min(1.12, gamma_pdf(x, kv, 1.0))) for x in xs]
            col = GREEN if kv < 1.3 else (BLUE if kv < 3.5 else GOLD)
            curve = VMobject(color=col, stroke_width=4.5).set_points_smoothly(pts)
            fill = Polygon(ax2.c2p(xs[0], 0), *pts, ax2.c2p(xs[-1], 0), color=col, fill_color=col, fill_opacity=0.28, stroke_width=0)
            return VGroup(fill, curve)

        def dyn_k_txt():
            kv = k_tr.get_value()
            if kv < 1.25:
                msg = "k = 1 → Chính là Exponential(λ)! Chờ chỉ 1 sự kiện nên cao nhất ở 0."
            elif kv < 3.2:
                msg = "k = 2..3 → Bắt đầu từ 0, phồng đỉnh rõ rệt, lệch phải."
            else:
                msg = "k ≥ 5 → Tổng nhiều khoảng chờ → Tiến dần về hình CHUÔNG (CLT)!"
            return para(f"Gamma(k = {kv:.1f}, λ = 1.0)  |  E[T] = k/λ = {kv:.1f}\n{msg}", 20, GOLD, y=-3.2, w=7.6)

        live_g = always_redraw(dyn_gamma)
        live_kt = always_redraw(dyn_k_txt)

        self.play(Create(ax2), FadeIn(x2_lbls), FadeIn(live_g), FadeIn(live_kt), run_time=1.0)
        self.wait(1.2)
        self.play(k_tr.animate.set_value(2.5), run_time=3.5, rate_func=smooth)
        self.wait(1.2)
        self.play(k_tr.animate.set_value(5.5), run_time=4.0, rate_func=smooth)
        self.wait(1.4)

        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.2, 0])
        form = para("Gamma(k, λ): Tổng k thời gian chờ Exponential (miền x > 0)\nTrong Bayes: Prior liên hợp hoàn hảo cho tốc độ λ của Poisson!", 20, GOLD, y=-5.2, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.2)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
