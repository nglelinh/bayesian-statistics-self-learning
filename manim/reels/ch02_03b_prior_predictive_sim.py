import json, math, os
import numpy as np
from common import *


def beta_pdf(x, a, b):
    x = min(0.995, max(0.005, x))
    lb = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    return min(4.0, math.exp((a - 1) * math.log(x) + (b - 1) * math.log(1 - x) - lb))


class PriorPredictiveSim(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 02 · BÀI 2.3 (VIDEO 2/2)",
            "Prior Predictive Check:\nThử nghiệm Prior TRƯỚC khi chạm Dữ liệu!",
            "Rút θ từ Prior → Sinh dữ liệu giả → Kiểm tra xem có phi lý không",
            hold=2.0,
        )

        mark("s1")
        c = cap("Quy trình 2 bước: Rút θ từ Prior → Mô phỏng dữ liệu giả k/100!", 22, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        # Top: Prior Beta(5, 5)
        ax_top = Axes(x_range=[0, 1, 0.2], y_range=[0, 3.0, 1], x_length=7.4, y_length=2.8,
                      axis_config={"color": DIM, "include_tip": False}).move_to([0, 2.75, 0])
        xs = np.linspace(0.01, 0.99, 120)
        p_cur = VMobject(color=BLUE, stroke_width=4).set_points_smoothly([ax_top.c2p(x, beta_pdf(x, 5, 5)) for x in xs])
        t_top = para("1. Prior Beta(5, 5): Rút ngẫu nhiên tham số θ⁽ˢ⁾", 19, BLUE, y=4.45, w=7.2)

        # Bottom: Predicted k out of 100 (10 bins of width 10)
        ax_bot = Axes(x_range=[0, 100, 20], y_range=[0, 0.30, 0.1], x_length=7.4, y_length=3.1,
                      axis_config={"color": DIM, "include_tip": False}).move_to([0, -1.75, 0])
        xl_b = VGroup(*[Text(str(x), font=FONT, font_size=15, color=DIM).next_to(ax_bot.c2p(x, 0), DOWN, buff=0.12) for x in range(0, 101, 20)])
        t_bot = para("2. Phân phối Dự báo Tiên nghiệm: Số thành công k / 100 thử nghiệm", 19, GREEN, y=0.15, w=7.4)

        counts = [0] * 10
        bars = VGroup(*[
            Rectangle(width=0.62, height=0.02, color=GREEN, fill_color=GREEN, fill_opacity=0.75)
            .move_to(ax_bot.c2p(5 + i * 10, 0) + UP * 0.01) for i in range(10)
        ])
        stat = para("Đã mô phỏng: 0 / 80 thế giới giả lập", 20, GOLD, y=-4.55, w=7.4)

        self.play(Create(ax_top), Create(p_cur), FadeIn(t_top), Create(ax_bot), FadeIn(xl_b), FadeIn(t_bot), FadeIn(bars), FadeIn(stat), run_time=1.4)

        rng = np.random.default_rng(2026)
        # First 5 draws visually drop from top Prior curve into bottom histogram!
        for s in range(5):
            th = float(rng.beta(5, 5))
            k = int(rng.binomial(100, th))
            bi = min(9, k // 10)
            counts[bi] += 1
            d_top = Dot(ax_top.c2p(th, beta_pdf(th, 5, 5)), radius=0.11, color=GOLD)
            self.play(FadeIn(d_top, scale=1.5), run_time=0.35)
            self.play(
                d_top.animate.move_to(ax_bot.c2p(5 + bi * 10, 0.08)),
                Transform(stat, para(f"Mẫu #{s+1}: Rút θ = {th:.2f}  →  Sinh ra k = {k}/100 thành công!", 20, GOLD, y=-4.55, w=7.4)),
                run_time=0.55,
            )
            self.remove(d_top)

        # Next 75 draws in 5 brisk bursts
        for w in range(5):
            for _ in range(15):
                th = float(rng.beta(5, 5))
                k = int(rng.binomial(100, th))
                counts[min(9, k // 10)] += 1
            tot = 5 + (w + 1) * 15
            anims = [Transform(stat, para(f"Đã mô phỏng: {tot} / 80 thế giới  |  Dữ liệu giả nằm gọn trong [20, 80]!", 20, GOLD, y=-4.55, w=7.6))]
            for i in range(10):
                frac = counts[i] / tot
                nh = max(0.02, min(3.0, frac * (3.1 / 0.30)))
                nr = Rectangle(width=0.62, height=nh, color=GREEN, fill_color=GREEN, fill_opacity=0.78).move_to(ax_bot.c2p(5 + i * 10, 0) + UP * (nh / 2))
                anims.append(Transform(bars[i], nr))
            self.play(*anims, run_time=0.5)

        verdict = para("Prior Predictive Check hợp lý: Prior Beta(5,5) tạo ra dữ liệu rất tự nhiên!\nNếu thấy dự báo phi lý (vd: chiều cao người = −50 cm), hãy sửa Prior NGAY!", 19, GOLD, y=-5.6, w=7.6)
        self.play(FadeIn(verdict), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
