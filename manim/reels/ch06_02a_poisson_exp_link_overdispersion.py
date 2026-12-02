import json, math, os
import numpy as np
from common import *


class PoissonExpLinkOverdispersion(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 06 · BÀI 6.2",
            "Hồi quy Poisson (Dữ liệu Đếm):\nHàm Mũ e^(α+βx) & Bẫy Quá phân tán",
            "Dự báo số lượt ghé quán & Khi nào đổi sang Negative Binomial",
            hold=2.0,
        )

        mark("s1")
        c = cap("1. Đếm số khách (0, 1, 2...): Hàm liên kết Log ép tốc độ λ > 0!", 22, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        ax = Axes(x_range=[0, 5, 1], y_range=[0, 26, 5], x_length=7.4, y_length=4.8,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"{x}đ", font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.12) for x in [0, 1, 2, 3, 4, 5]])
        rng = np.random.default_rng(602)
        xs = np.linspace(0.2, 4.8, 22)
        ys = [int(rng.poisson(2.0 * math.exp(0.45 * x))) for x in xs]
        dots = VGroup(*[Dot(ax.c2p(x, min(25, y)), radius=0.085, color=BLUE) for x, y in zip(xs, ys)])
        exp_c = ax.plot(lambda x: 2.0 * math.exp(0.45 * x), x_range=[0, 4.9], color=GOLD, stroke_width=4.5)
        st = para("log(λ) = α + β·x  ⇔  λ = exp(α + β·x): Luôn DƯƠNG và tăng theo tỷ lệ nhân!\nMỗi đơn vị X tăng nhân tốc độ kỳ vọng thêm e^β ≈ 1.57× (Rate Ratio)!", 19, GOLD, y=-2.85, w=7.6)

        self.play(Create(ax), FadeIn(xl), FadeIn(dots), Create(exp_c), FadeIn(st), run_time=2.4)
        self.wait(2.0)

        # Act 2: Overdispersion warning (Poisson Var = Mean vs Real Data Var >> Mean!)
        mark("s2")
        c = swap_cap(self, c, cap("2. Cảnh báo Quá phân tán: Dữ liệu thực rộng hơn Poisson rất nhiều!", 21, RED))
        ys_over = [int(rng.negative_binomial(2.5, 2.5 / (2.5 + 2.0 * math.exp(0.45 * x)))) for x in xs]
        dots_over = VGroup(*[Dot(ax.c2p(x, min(25.5, y)), radius=0.085, color=RED) for x, y in zip(xs, ys_over)])
        st2 = para("Các chấm ĐỎ văng xa đường vàng hơn hẳn dự báo Poisson!\nVì Poisson ép Var = λ. Giải pháp: Dùng NEGATIVE BINOMIAL (thêm tham số φ)!", 19, RED, y=-2.85, w=7.6)
        self.play(ReplacementTransform(dots, dots_over), ReplacementTransform(st, st2), run_time=2.2)
        self.wait(2.0)

        box = RoundedRectangle(width=7.8, height=1.35, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("yᵢ ~ Poisson(exp(α + β·xᵢ + log(Exposure)))\nNếu Var(y) > Mean(y) trong kiểm tra PPC → Chuyển sang Negative Binomial ngay!", 18, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
