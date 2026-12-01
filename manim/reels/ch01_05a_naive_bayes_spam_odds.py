import json, math, os
from common import *


class NaiveBayesSpamOdds(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 01 · BÀI 1.5 (ỨNG DỤNG HIỆN ĐẠI)",
            "Bộ lọc Spam Naive Bayes:\nNhân Tỷ số Odds qua từng Từ khóa!",
            "Từ 20% ban đầu vọt lên 91% SPAM chỉ sau 2 từ khóa",
            hold=2.0,
        )

        mark("s1")
        c = cap("Email mới đến: Bộ lọc Naive Bayes đọc từng từ để cập nhật Odds!", 23, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        mail = RoundedRectangle(width=7.4, height=1.8, corner_radius=0.18, color=BLUE, fill_color=CELL, fill_opacity=0.95).move_to([0, 3.6, 0])
        m_txt = para("Tiêu đề: 'Chúc mừng bạn nhận quà MIỄN PHÍ — TRÚNG THƯỞNG 100%!'", 20, WHITE, y=3.6, w=7.0)

        # Live probability meter
        p_tr = ValueTracker(0.20)
        bg = RoundedRectangle(width=7.2, height=1.1, corner_radius=0.16, color=DIM, fill_color=CELL, fill_opacity=0.95).move_to([0, 1.35, 0])

        def dyn_meter():
            p = p_tr.get_value()
            w = max(0.15, 7.0 * p)
            col = GREEN if p < 0.35 else (GOLD if p < 0.75 else RED)
            fg = RoundedRectangle(width=w, height=0.9, corner_radius=0.12, color=col, fill_color=col, fill_opacity=0.85, stroke_width=0)
            fg.move_to(bg.get_center()).align_to(bg, LEFT).shift(RIGHT * 0.1)
            odds = p / (1 - p)
            lbl = Text(f"P(SPAM) = {p*100:.1f}%   (Odds = {odds:.2f} : 1)", font=FONT, font_size=23, color=WHITE).move_to(bg)
            return VGroup(fg, lbl)

        meter = always_redraw(dyn_meter)
        step_box = RoundedRectangle(width=7.4, height=2.2, corner_radius=0.18, color=GREEN, fill_color=CELL, fill_opacity=0.94).move_to([0, -1.25, 0])
        step_t = para("Bước 0 — PRIOR (trước khi đọc chữ nào):\n20% email gửi tới là Spam  ⇒  Odds ban đầu = 0.20 / 0.80 = 0.25 : 1", 20, GREEN, y=-1.25, w=6.9)

        self.play(FadeIn(mail), FadeIn(m_txt), FadeIn(bg), FadeIn(meter), FadeIn(step_box), FadeIn(step_t), run_time=1.3)
        self.wait(1.6)

        # Word 1: "MIỄN PHÍ" -> Likelihood Ratio (Bayes Factor) = 8x!
        # Odds: 0.25 * 8 = 2.0 -> P = 2 / 3 = 66.7%!
        mark("s2")
        self.play(
            p_tr.animate.set_value(2.0 / 3.0),
            step_box.animate.set_stroke(GOLD, width=3.5),
            Transform(step_t, para("Bước 1 — Quét thấy từ 'MIỄN PHÍ' (Bayes Factor = ×8):\nTừ này xuất hiện trong Spam gấp 8 lần thư thường!\nOdds mới = 0.25 × 8 = 2.0 : 1  ⇒  P(SPAM) nhảy lên 66.7%!", 19, GOLD, y=-1.25, w=6.9)),
            run_time=2.4,
            rate_func=smooth,
        )
        self.wait(1.8)

        # Word 2: "TRÚNG THƯỞNG" -> Bayes Factor = 5x!
        # Odds: 2.0 * 5 = 10.0 -> P = 10 / 11 = 90.9%!
        mark("s3")
        self.play(
            p_tr.animate.set_value(10.0 / 11.0),
            step_box.animate.set_stroke(RED, width=4),
            Transform(step_t, para("Bước 2 — Quét thêm từ 'TRÚNG THƯỞNG' (Bayes Factor = ×5):\nOdds mới = 2.0 × 5 = 10.0 : 1  ⇒  P(SPAM) = 10/11 = 90.9%!\n→ Tự động chuyển thẳng vào thư mục SPAM!", 19, RED, y=-1.25, w=6.9)),
            run_time=2.4,
            rate_func=smooth,
        )
        self.wait(1.8)

        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -4.45, 0])
        form = para("Dạng Tỷ số Odds của Định lý Bayes:\nPosterior Odds = Prior Odds × BF(từ 1) × BF(từ 2) × ...\nCùng nguyên lý cho phát hiện gian lận thẻ tín dụng & hiệu chỉnh LLM!", 19, GOLD, y=-4.45, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.6)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
