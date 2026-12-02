import json, math, os
import numpy as np
from common import *


def beta_pdf(x, a, b):
    x = min(0.995, max(0.005, x))
    lb = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    return min(15.0, math.exp((a - 1) * math.log(x) + (b - 1) * math.log(1 - x) - lb))


class FiveStarShrinkageThompson(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 02 · BÀI 2.7 (ỨNG DỤNG HIỆN ĐẠI)",
            "5 Sao (1 đánh giá) vs 4.8 Sao (50 đánh giá):\nXếp hạng Bayes & Co cụm!",
            "Giải bài toán thương mại điện tử bằng cặp liên hợp Beta–Binomial",
            hold=2.0,
        )

        mark("s1")
        c = cap("Bạn chọn mua shop nào trên sàn Thương mại Điện tử?", 25, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        bA = RoundedRectangle(width=3.6, height=1.9, corner_radius=0.16, color=RED, fill_color=CELL, fill_opacity=0.95).move_to([-2.0, 3.6, 0])
        tA = para("SẢN PHẨM A\n1 / 1 đánh giá tốt\nTrung bình thô = 100%\n(Nhưng quá ít dữ liệu!)", 18, RED, x=-2.0, y=3.6, w=3.2)
        bB = RoundedRectangle(width=3.6, height=1.9, corner_radius=0.16, color=GREEN, fill_color=CELL, fill_opacity=0.95).move_to([2.0, 3.6, 0])
        tB = para("SẢN PHẨM B\n48 / 50 đánh giá tốt\nTrung bình thô = 96%\n(Rất nhiều bằng chứng!)", 18, GREEN, x=2.0, y=3.6, w=3.2)

        self.play(FadeIn(bA), FadeIn(tA), FadeIn(bB), FadeIn(tB), run_time=1.4)
        self.wait(1.4)

        # Plot both posteriors under Prior Beta(8, 2) (industry prior 80%)
        # Product A: Beta(8+1, 2+0) = Beta(9, 2) -> Mean = 9/11 = 81.8%!
        # Product B: Beta(8+48, 2+2) = Beta(56, 4) -> Mean = 56/60 = 93.3%!
        mark("s2")
        c = swap_cap(self, c, cap("Thêm Prior sàn Beta(8, 2) (80%): Co cụm Bayes lật ngược thứ hạng!", 22, BLUE))

        ax = Axes(x_range=[0.4, 1.0, 0.1], y_range=[0, 14.5, 3], x_length=7.4, y_length=4.4,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, -0.35, 0])
        xl = VGroup(*[Text(f"{int(x*100)}%", font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.12) for x in [0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]])
        xs = np.linspace(0.41, 0.992, 150)

        pA_pts = [ax.c2p(x, beta_pdf(x, 9, 2)) for x in xs]
        pB_pts = [ax.c2p(x, beta_pdf(x, 56, 4)) for x in xs]
        cA = VMobject(color=RED, stroke_width=4).set_points_smoothly(pA_pts)
        fA = Polygon(ax.c2p(xs[0], 0), *pA_pts, ax.c2p(xs[-1], 0), color=RED, fill_color=RED, fill_opacity=0.25, stroke_width=0)
        cB = VMobject(color=GREEN, stroke_width=4.5).set_points_smoothly(pB_pts)
        fB = Polygon(ax.c2p(xs[0], 0), *pB_pts, ax.c2p(xs[-1], 0), color=GREEN, fill_color=GREEN, fill_opacity=0.32, stroke_width=0)

        lA = DashedLine(ax.c2p(9 / 11, 0), ax.c2p(9 / 11, 13.5), color=RED, stroke_width=2.5)
        lB = DashedLine(ax.c2p(56 / 60, 0), ax.c2p(56 / 60, 13.5), color=GREEN, stroke_width=2.5)
        res = para("• Sản phẩm A → Beta(9, 2): Bị kéo về Prior, E[θ] = 81.8% (rộng, rủi ro cao)\n• Sản phẩm B → Beta(56, 4): Dữ liệu áp đảo, E[θ] = 93.3% (hẹp, thắng áp đảo)!", 19, GOLD, y=-3.8, w=7.6)

        self.play(Create(ax), FadeIn(xl), FadeIn(fA), Create(cA), Create(lA), run_time=1.6)
        self.play(FadeIn(fB), Create(cB), Create(lB), FadeIn(res), run_time=1.8)
        self.wait(1.6)

        box = RoundedRectangle(width=7.8, height=1.45, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.45, 0])
        form = para("Beta–Binomial giúp hệ thống xếp hạng & Thompson Sampling chạy trong O(1):\nChỉ cần cộng 2 con số (α + k, β + n − k) cho hàng triệu sản phẩm theo thời gian thực!", 18, GOLD, y=-5.45, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
