import json, math, os
import numpy as np
from common import *


class TipsAdditiveVsLog(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 04 · BÀI 4.5 (CASE STUDY TIPS)",
            "Tiền Tip Nhà hàng:\nVì sao Nhiễu Cộng sụp đổ ở Hai đầu Hóa đơn?",
            "Đi trọn quy trình 6 bước: Phát hiện hình phễu → Chuyển sang log(tip)",
            hold=2.0,
        )

        mark("s1")
        c = cap("1. Mô hình cơ sở tip ~ Normal(α + β·bill, σ): Lỗi ngay ở bill nhỏ!", 21, RED)
        self.play(FadeIn(c), run_time=0.5)

        rng = np.random.default_rng(405)
        bills = np.linspace(5, 50, 36)
        tips = 0.16 * bills * np.exp(rng.normal(0, 0.22, size=len(bills)))

        ax = Axes(x_range=[0, 55, 10], y_range=[-2, 12, 2], x_length=7.4, y_length=4.8,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(f"${x}", font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, -2), DOWN, buff=0.12) for x in [0, 10, 20, 30, 40, 50]])
        dots = VGroup(*[Dot(ax.c2p(b, t), radius=0.075, color=WHITE) for b, t in zip(bills, tips)])
        zero_l = DashedLine(ax.c2p(0, 0), ax.c2p(55, 0), color=DIM, stroke_width=2)

        # Constant-width additive band (goes negative at bill=$5!)
        band_add = Polygon(
            ax.c2p(5, 0.15 * 5 + 2.0), ax.c2p(50, 0.15 * 50 + 2.0),
            ax.c2p(50, 0.15 * 50 - 2.0), ax.c2p(5, 0.15 * 5 - 2.0),
            color=RED, fill_color=RED, fill_opacity=0.25, stroke_width=2,
        )
        st = para("Nhiễu cộng σ = ±$2.0 giữ độ rộng cố định:\n• Hóa đơn $5 → Dự báo tiền tip ÂM (−$1.2) — vô lý!\n• Hóa đơn $50 → Bỏ lọt các bàn tip hào phóng!", 19, RED, y=-2.85, w=7.6)

        self.play(Create(ax), FadeIn(xl), Create(zero_l), FadeIn(dots), FadeIn(band_add), FadeIn(st), run_time=2.2)
        self.wait(2.0)

        # Act 2: Multiplicative / Log-Normal model -> funnel-shaped natural band!
        mark("s2")
        c = swap_cap(self, c, cap("2. Can thiệp: Mô hình log(tip) ~ Normal(μ, σ) → Khớp hoàn hảo!", 21, GREEN))
        band_log = Polygon(
            ax.c2p(5, 0.16 * 5 * 1.55), ax.c2p(50, 0.16 * 50 * 1.55),
            ax.c2p(50, 0.16 * 50 * 0.65), ax.c2p(5, 0.16 * 5 * 0.65),
            color=GREEN, fill_color=GREEN, fill_opacity=0.28, stroke_width=2.5,
        )
        st2 = para("Chuyển sang thang Log (nhiễu nhân ±22%):\n• Tip LUÔN DƯƠNG (> $0) ở mọi hóa đơn\n• Dải dự đoán tự nhiên mở rộng theo tỷ lệ hóa đơn!", 19, GREEN, y=-2.85, w=7.6)

        self.play(ReplacementTransform(band_add, band_log), ReplacementTransform(st, st2), run_time=2.5)
        self.wait(2.0)

        box = RoundedRectangle(width=7.8, height=1.35, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("Bài học PPC thực chiến: Khi thấy hình phễu & giá trị biên bị vi phạm,\nhãy đổi cấu trúc phân phối (Log-Normal / Gamma) thay vì ép Normal cộng!", 18, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
