import json, math, os
from common import *


class FraudDetectionBaseRate(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 01 · BÀI 1.5 (GIAN LẬN THANH TOÁN)",
            "Chống Gian lận Thẻ tín dụng:\nCạm bẫy Tỷ lệ nền 0.1%!",
            "Vì sao AI chính xác 99% vẫn khóa nhầm 91% khách hàng thật?",
            hold=2.0,
        )

        mark("s1")
        c = cap("10.000 giao dịch thẻ/phút — Chỉ có 0.1% (10 ca) là GIAN LẬN!", 22, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        # Clean 3-row funnel visualization for 10,000 transactions
        top_b = RoundedRectangle(width=7.4, height=1.25, corner_radius=0.16, color=BLUE, fill_color=CELL, fill_opacity=0.95).move_to([0, 3.6, 0])
        top_t = para("10.000 giao dịch thẻ tín dụng (Tỷ lệ gian lận thật = 0.1%)", 20, BLUE, y=3.6, w=7.0)

        l_box = RoundedRectangle(width=3.55, height=1.65, corner_radius=0.16, color=RED, fill_color=CELL, fill_opacity=0.94).move_to([-1.95, 1.45, 0])
        l_t = para("Gian lận THẬT\n10 giao dịch\nAI bắt trúng 99%:\n→ 10 cảnh báo THẬT", 18, RED, x=-1.95, y=1.45, w=3.2)

        r_box = RoundedRectangle(width=3.55, height=1.65, corner_radius=0.16, color=GREEN, fill_color=CELL, fill_opacity=0.94).move_to([1.95, 1.45, 0])
        r_t = para("Khách hàng HỢP LỆ\n9.990 giao dịch\nBáo nhầm chỉ 1%:\n→ 100 cảnh báo GIẢ!", 18, GREEN, x=1.95, y=1.45, w=3.2)

        a1 = Arrow(top_b.get_bottom() + LEFT * 1.2, l_box.get_top(), buff=0.08, color=RED)
        a2 = Arrow(top_b.get_bottom() + RIGHT * 1.2, r_box.get_top(), buff=0.08, color=GREEN)

        self.play(FadeIn(top_b), FadeIn(top_t), Create(a1), Create(a2), FadeIn(l_box), FadeIn(l_t), FadeIn(r_box), FadeIn(r_t), run_time=2.0)
        self.wait(1.6)

        # Ratio bar of 110 alerts: 10 real vs 100 false!
        mark("s2")
        bar_real = Rectangle(width=7.2 * (10 / 110), height=0.9, color=RED, fill_color=RED, fill_opacity=0.9).move_to([-3.6 + 3.6 * (10 / 110), -0.75, 0])
        bar_fake = Rectangle(width=7.2 * (100 / 110), height=0.9, color=GOLD, fill_color=GOLD, fill_opacity=0.82).next_to(bar_real, RIGHT, buff=0)
        lbl_r = Text("10", font=FONT, font_size=17, color=WHITE).move_to(bar_real)
        lbl_f = Text("100 khách thật bị khóa nhầm (90.9%)", font=FONT, font_size=18, color="#0e0e10").move_to(bar_fake)
        t_mid = para("Chỉ dùng 1 tín hiệu cảnh báo: P(Gian lận | Cảnh báo) = 10 / 110 = 9.1%!", 20, RED, y=-1.85, w=7.6)

        self.play(FadeIn(bar_real), FadeIn(bar_fake), FadeIn(lbl_r), FadeIn(lbl_f), FadeIn(t_mid), run_time=1.6)
        self.wait(1.8)

        # Scene 3: Bayesian Sequential Updating solves it! Add Signal 2 (IP nước ngoài + 3h sáng, BF = 100x)
        mark("s3")
        c = swap_cap(self, c, cap("Giải pháp Bayes: Kết hợp thêm tín hiệu thứ 2 (IP lạ + 3h sáng)!", 22, GREEN))
        p_tr = ValueTracker(10.0 / 110.0)
        bg = RoundedRectangle(width=7.2, height=1.0, corner_radius=0.14, color=DIM, fill_color=CELL, fill_opacity=0.95).move_to([0, -3.35, 0])

        def dyn_m():
            p = p_tr.get_value()
            w = max(0.15, 7.0 * p)
            col = GOLD if p < 0.6 else RED
            fg = RoundedRectangle(width=w, height=0.82, corner_radius=0.10, color=col, fill_color=col, fill_opacity=0.88, stroke_width=0)
            fg.move_to(bg.get_center()).align_to(bg, LEFT).shift(RIGHT * 0.1)
            lbl = Text(f"P(Gian lận) = {p*100:.1f}%", font=FONT, font_size=23, color=WHITE).move_to(bg)
            return VGroup(fg, lbl)

        live_m = always_redraw(dyn_m)
        end_t = para("Thêm bằng chứng 2 (IP lạ + 3h sáng, BF = ×100): Odds 0.10 × 100 = 10:1 → 90.9%!\nNgân hàng chỉ khóa thẻ khi hậu nghiệm vượt ngưỡng tổn thất — tránh làm phiền khách thật!", 19, GOLD, y=-4.95, w=7.6)

        self.play(FadeIn(bg), FadeIn(live_m), run_time=0.8)
        self.play(p_tr.animate.set_value(10.0 / 11.0), FadeIn(end_t), run_time=2.6, rate_func=smooth)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
