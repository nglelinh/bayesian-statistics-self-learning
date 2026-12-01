import json, math, os
import numpy as np
from common import *


class ClinicalTrialComparison(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 01 · BÀI 1.4 (VIDEO 2/2)",
            "Thử nghiệm Lâm sàng (16/20 vs 12/20):\nFrequentist bác bỏ hay Bayes giữ lại?",
            "Cùng một dữ liệu thuốc mới — Hai quyết định trái ngược",
            hold=2.0,
        )

        mark("s1")
        c = cap("Cùng 1 thử nghiệm thuốc: Nhóm Thuốc 16/20 (80%) vs Đối chứng 12/20 (60%)", 21, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        # Two clean data cards
        b_ctrl = RoundedRectangle(width=3.6, height=1.6, corner_radius=0.16, color=DIM, fill_color=CELL, fill_opacity=0.95).move_to([-2.0, 3.6, 0])
        t_ctrl = para("NHÓM ĐỐI CHỨNG\n12 / 20 khỏi bệnh\n(60%)", 20, WHITE, x=-2.0, y=3.6, w=3.2)
        b_trt = RoundedRectangle(width=3.6, height=1.6, corner_radius=0.16, color=GREEN, fill_color=CELL, fill_opacity=0.95).move_to([2.0, 3.6, 0])
        t_trt = para("NHÓM THUỐC MỚI\n16 / 20 khỏi bệnh\n(80%  →  +20%!)", 20, GREEN, x=2.0, y=3.6, w=3.2)
        self.play(FadeIn(b_ctrl), FadeIn(t_ctrl), FadeIn(b_trt), FadeIn(t_trt), run_time=1.3)

        # Frequentist verdict box
        f_box = RoundedRectangle(width=7.4, height=1.8, corner_radius=0.18, color=RED, fill_color="#2a1216", fill_opacity=0.94).move_to([0, 1.35, 0])
        f_txt = para("GÓC NHÌN FREQUENTIST (Kiểm định hai tỷ lệ):\np-value = 0.134 > 0.05  ⇒  'KHÔNG có ý nghĩa thống kê!'\nQuyết định nhị phân: Không đủ bằng chứng bác bỏ H₀!", 19, RED, y=1.35, w=7.0)
        self.play(FadeIn(f_box), FadeIn(f_txt), run_time=1.4)
        self.wait(1.8)

        # Bayesian Posterior of (p_treat - p_ctrl) from 20,000 Beta draws!
        mark("s2")
        c = swap_cap(self, c, cap("Góc nhìn Bayes: Tính thẳng phân phối hiệu (p_thuốc − p_đối_chứng)!", 22, GREEN))

        rng = np.random.default_rng(2026)
        p_c = rng.beta(2 + 12, 2 + 8, size=30000)
        p_t = rng.beta(2 + 16, 2 + 4, size=30000)
        diff = p_t - p_c
        prob_better = float(np.mean(diff > 0))  # ~0.923!

        ax = Axes(x_range=[-0.35, 0.65, 0.2], y_range=[0, 3.6, 1.0], x_length=7.4, y_length=3.6,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, -2.0, 0])
        xl = VGroup(*[Text(f"{x:+.1f}", font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.12) for x in [-0.2, 0.0, 0.2, 0.4, 0.6]])
        zero_l = DashedLine(ax.c2p(0, 0), ax.c2p(0, 3.4), color=WHITE, stroke_width=2.5)

        # Smooth histogram density of diff
        edges = np.linspace(-0.35, 0.65, 36)
        hist, _ = np.histogram(diff, bins=edges, density=True)
        mids = 0.5 * (edges[:-1] + edges[1:])
        bw = (edges[1] - edges[0]) * (7.4 / 1.0) * 0.92
        bars = VGroup()
        for m, h_val in zip(mids, hist):
            col = GREEN if m > 0 else RED
            bh = max(0.02, min(3.5, h_val * (3.6 / 3.6)))
            r = Rectangle(width=bw, height=bh, color=col, fill_color=col, fill_opacity=0.80, stroke_width=0.6)
            r.move_to(ax.c2p(m, 0) + UP * (bh / 2))
            bars.add(r)

        b_lbl = para(f"Xác suất thuốc mới tốt hơn: P(p_thuốc > p_đối_chứng | D) = {prob_better*100:.1f}%!\nThay vì vứt bỏ vì p = 0.134, Bayes chỉ rõ tín hiệu rất mạnh → Nên thử tiếp cỡ mẫu lớn hơn!", 19, GOLD, y=-5.05, w=7.6)

        self.play(Create(ax), FadeIn(xl), Create(zero_l), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(b, shift=UP*0.2) for b in bars], lag_ratio=0.04), run_time=2.2)
        self.play(FadeIn(b_lbl), run_time=1.2)
        self.wait(2.6)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
