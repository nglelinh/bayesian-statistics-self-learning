import json, math, os
import numpy as np
from common import *


def beta_pdf(x, a, b):
    x = min(0.995, max(0.005, x))
    log_b = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    val = math.exp((a - 1.0) * math.log(x) + (b - 1.0) * math.log(1.0 - x) - log_b)
    return min(5.8, val)


class BetaShapeExplorer(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 00 · BÀI 0.5 (VIDEO 3/4)",
            "Phân phối Beta(α, β):\nCon tắc kè hoa của Xác suất trên [0, 1]",
            "5 dáng hình kinh điển & Cập nhật trực tiếp từng lượt click",
            hold=2.0,
        )

        # =====================================================================
        # SCENE 1: Smooth morph through 5 iconic Beta shapes!
        # =====================================================================
        mark("s1")
        c = cap("Beta(α, β) biến hình theo niềm tin: 5 dáng hình kinh điển", 25, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        a_tr = ValueTracker(1.0)
        b_tr = ValueTracker(1.0)
        axes = Axes(x_range=[0, 1.0, 0.2], y_range=[0, 6.0, 1.0], x_length=7.4, y_length=5.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.0, 0])
        x_lbls = VGroup(*[Text(f"{x:.1f}", font=FONT, font_size=17, color=DIM).next_to(axes.c2p(x, 0), DOWN, buff=0.14) for x in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])

        def dyn_beta():
            a, b = a_tr.get_value(), b_tr.get_value()
            xs = np.linspace(0.008, 0.992, 120)
            pts = [axes.c2p(x, beta_pdf(x, a, b)) for x in xs]
            curve = VMobject(color=BLUE, stroke_width=4.5).set_points_smoothly(pts)
            fill = Polygon(axes.c2p(xs[0], 0), *pts, axes.c2p(xs[-1], 0), color=BLUE, fill_color=BLUE, fill_opacity=0.28, stroke_width=0)
            mu = a / (a + b)
            mu_line = DashedLine(axes.c2p(mu, 0), axes.c2p(mu, beta_pdf(mu, a, b)), color=GOLD, stroke_width=2.5)
            return VGroup(fill, curve, mu_line)

        def dyn_ab_lbl():
            a, b = a_tr.get_value(), b_tr.get_value()
            return para(f"α = {a:.1f}  |  β = {b:.1f}  |  Kỳ vọng E[p] = α/(α+β) = {a/(a+b):.2f}", 22, GOLD, y=-2.65, w=7.4)

        live_beta = always_redraw(dyn_beta)
        live_ab = always_redraw(dyn_ab_lbl)
        desc_txt = para("1. Beta(1, 1) — Đều tuyệt đối: Chưa biết gì về tỷ lệ p ∈ [0, 1]!", 21, WHITE, y=-3.85, w=7.6)

        self.play(Create(axes), FadeIn(x_lbls), FadeIn(live_beta), FadeIn(live_ab), FadeIn(desc_txt), run_time=1.2)
        self.wait(1.8)

        morphs = [
            (0.5, 0.5, RED, "2. Beta(0.5, 0.5) — Hình chữ U (Jeffreys Prior):\nHoặc rất gần 0, hoặc rất gần 1 (ví dụ: đồng xu bị lệch cực đoan)!"),
            (1.0, 5.0, GREEN, "3. Beta(1, 5) — Hình chữ J dốc xuống:\nSự kiện hiếm như tỷ lệ bấm quảng cáo (CTR) thường rất nhỏ!"),
            (2.5, 8.0, BLUE, "4. Beta(2.5, 8) — Lệch phải có đỉnh rõ:\nKhách mua hàng quanh 20%, hiếm khi vượt quá 50%!"),
            (18.0, 18.0, GOLD, "5. Beta(18, 18) — Chuông hẹp sắc nét:\nCàng nhiều dữ liệu ảo (α + β lớn), niềm tin càng chắc chắn quanh 0.5!"),
        ]
        for na, nb, col, text_s in morphs:
            new_d = para(text_s, 21, col, y=-3.85, w=7.6)
            self.play(
                a_tr.animate.set_value(na),
                b_tr.animate.set_value(nb),
                Transform(desc_txt, new_d),
                run_time=2.8,
                rate_func=smooth,
            )
            self.wait(1.8)

        # =====================================================================
        # SCENE 2: Live A/B Test — watch clicks arrive 1-by-1 & morph Beta!
        # =====================================================================
        mark("s2")
        c = swap_cap(self, c, cap("Thực chiến: Từng lượt click làm đường Beta co hẹp trực tiếp!", 24, GREEN))
        self.play(
            a_tr.animate.set_value(2.0),
            b_tr.animate.set_value(2.0),
            Transform(desc_txt, para("Khởi đầu Prior nhẹ Beta(2, 2). Quan sát 20 khách truy cập trang web:", 21, WHITE, y=-3.85, w=7.6)),
            run_time=1.4,
        )

        # Row of 20 visitor dots below
        clicks = [1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0]  # 7 clicks / 20 visits (35%)
        v_dots = VGroup(*[
            Circle(radius=0.14, color=DIM, fill_color=CELL, fill_opacity=0.9, stroke_width=2)
            .move_to([-3.42 + i * 0.36, -5.05, 0])
            for i in range(20)
        ])
        self.play(FadeIn(v_dots), run_time=0.6)

        cur_a, cur_b = 2.0, 2.0
        for idx, clk in enumerate(clicks):
            if clk == 1:
                cur_a += 1.0
                col = GREEN
            else:
                cur_b += 1.0
                col = RED
            # Update in single crisp animation per visitor!
            self.play(
                v_dots[idx].animate.set_fill(col, opacity=0.95).set_stroke(col, width=2.5),
                a_tr.animate.set_value(cur_a),
                b_tr.animate.set_value(cur_b),
                run_time=0.45,
                rate_func=smooth,
            )

        end_msg = para("Sau 7 click / 20 lượt → Hậu nghiệm Beta(2+7, 2+13) = Beta(9, 15)!\nMỗi 'Click' cộng 1 vào α; mỗi 'Không click' cộng 1 vào β.", 20, GOLD, y=-3.85, w=7.6)
        self.play(Transform(desc_txt, end_msg), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
