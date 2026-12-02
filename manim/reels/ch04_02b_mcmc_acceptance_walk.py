import json, math, os
import numpy as np
from common import *


class McmcAcceptanceWalk(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 04 · BÀI 4.2b",
            "Thuật toán MCMC Metropolis–Hastings:\nĐề xuất — So sánh — Chấp nhận hay Từ chối?",
            "Lấy mẫu chính xác mà KHÔNG cần tính tích phân mẫu số p(D)!",
            hold=2.0,
        )

        mark("s1")
        c = cap("Bản đồ 2 đỉnh hậu nghiệm: Làm sao lấy mẫu không cần biết mẫu số p(D)?", 20, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        def target_p(x):
            return 0.65 * math.exp(-0.5 * ((x + 1.4) / 0.7) ** 2) + 0.95 * math.exp(-0.5 * ((x - 1.5) / 0.8) ** 2)

        ax = Axes(x_range=[-4, 4, 1], y_range=[0, 1.15, 0.25], x_length=7.4, y_length=4.4,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.4, 0])
        xs = np.linspace(-3.8, 3.8, 160)
        cur = VMobject(color=BLUE, stroke_width=4).set_points_smoothly([ax.c2p(x, target_p(x)) for x in xs])
        xl = VGroup(*[Text(str(x), font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.12) for x in [-3, -1, 0, 1, 3]])

        self.play(Create(ax), FadeIn(xl), Create(cur), run_time=1.5)

        # Walk 12 explicit proposals: show green ACCEPTED jumps and red REJECTED jumps!
        mark("s2")
        rng = np.random.default_rng(4242)
        cur_x = -2.2
        walker = Dot(ax.c2p(cur_x, target_p(cur_x)), radius=0.14, color=GOLD)
        st = para("Vị trí khởi đầu x₀ = −2.2. Mỗi bước thử nhảy ngẫu nhiên x* và tính tỷ số r = p(x*)/p(x)!", 19, WHITE, y=-1.65, w=7.6)
        self.play(FadeIn(walker, scale=1.5), FadeIn(st), run_time=1.0)

        # Histogram accumulating visited positions below
        n_bins = 16
        counts = [0] * n_bins
        ax_h = Axes(x_range=[-4, 4, 1], y_range=[0, 0.35, 0.1], x_length=7.4, y_length=2.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, -4.0, 0])
        h_bars = VGroup(*[
            Rectangle(width=0.38, height=0.02, color=GREEN, fill_color=GREEN, fill_opacity=0.72)
            .move_to(ax_h.c2p(-3.75 + i * 0.5, 0) + UP * 0.01) for i in range(n_bins)
        ])
        self.play(Create(ax_h), FadeIn(h_bars), run_time=0.8)

        # 10 visual steps
        for step in range(10):
            prop_x = max(-3.6, min(3.6, cur_x + float(rng.normal(0, 1.35))))
            ratio = min(1.0, target_p(prop_x) / target_p(cur_x))
            acc = (rng.random() < ratio)
            p_dot = Dot(ax.c2p(prop_x, target_p(prop_x)), radius=0.11, color=GREEN if acc else RED)
            arc = CurvedArrow(ax.c2p(cur_x, target_p(cur_x)), ax.c2p(prop_x, target_p(prop_x)), angle=-0.4, color=GREEN if acc else RED, stroke_width=2.5)
            msg = f"Bước {step+1}: Thử x* = {prop_x:+.2f} | r = {ratio:.2f} → " + ("CHẤP NHẬN ✓" if acc else "TỪ CHỐI ✗ (ở lại!)")
            self.play(Create(arc), FadeIn(p_dot), Transform(st, para(msg, 19, GREEN if acc else RED, y=-1.65, w=7.6)), run_time=0.55)
            if acc:
                cur_x = prop_x
                self.play(walker.animate.move_to(ax.c2p(cur_x, target_p(cur_x))), run_time=0.35)
            bi = min(n_bins - 1, max(0, int((cur_x + 4.0) / 0.5)))
            counts[bi] += 1
            self.remove(arc, p_dot)

        # Run 300 more fast steps in 6 waves so histogram converges to the exact bimodal shape!
        mark("s3")
        c = swap_cap(self, c, cap("Sau 300 bước: Tần suất ghé thăm khớp khít 2 đỉnh hậu nghiệm!", 22, GREEN))
        for w in range(6):
            for _ in range(50):
                prop_x = max(-3.8, min(3.8, cur_x + float(rng.normal(0, 1.35))))
                if rng.random() < min(1.0, target_p(prop_x) / target_p(cur_x)):
                    cur_x = prop_x
                bi = min(n_bins - 1, max(0, int((cur_x + 4.0) / 0.5)))
                counts[bi] += 1
            tot = sum(counts)
            anims = [walker.animate.move_to(ax.c2p(cur_x, target_p(cur_x)))]
            for i in range(n_bins):
                frac = counts[i] / tot
                nh = max(0.02, min(2.15, frac * (2.2 / 0.25)))
                nr = Rectangle(width=0.38, height=nh, color=GREEN, fill_color=GREEN, fill_opacity=0.75).move_to(ax_h.c2p(-3.75 + i * 0.5, 0) + UP * (nh / 2))
                anims.append(Transform(h_bars[i], nr))
            self.play(*anims, run_time=0.55)

        note = para("Tỷ số p*(x*)/p*(x) tự triệt tiêu hằng số mẫu số p(D)!\nNhờ đó MCMC lấy mẫu chính xác trên mọi mô hình nhiều chiều!", 19, GOLD, y=-5.7, w=7.6)
        self.play(FadeIn(note), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
