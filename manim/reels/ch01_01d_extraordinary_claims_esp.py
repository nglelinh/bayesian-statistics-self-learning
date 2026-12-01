import json, math, os
from common import *


class ExtraordinaryClaimsEsp(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 01 · BÀI 1.1 (VÍ DỤ KINH ĐIỂN)",
            "Thí nghiệm Ngoại cảm (Bem, 2011):\nCùng p = 0.01 nhưng Hai Kết luận!",
            "Tuyên bố phi thường đòi hỏi bằng chứng phi thường",
            hold=2.0,
        )

        mark("s1")
        c = cap("Cùng 1 bằng chứng mạnh (p = 0.01, Bayes Factor ≈ 10×)!", 24, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        # Two parallel tracks: Top = Plausible drug (Prior 50%), Bottom = ESP/Ngoại cảm (Prior 0.1%)
        p_drug = ValueTracker(0.50)
        p_esp = ValueTracker(0.001)

        def make_track(y, title, col, tracker):
            bg = RoundedRectangle(width=6.8, height=1.0, corner_radius=0.14, color=DIM, fill_color=CELL, fill_opacity=0.95).move_to([0, y, 0])
            val = tracker.get_value()
            w = max(0.08, 6.6 * val)
            fg = RoundedRectangle(width=w, height=0.82, corner_radius=0.10, color=col, fill_color=col, fill_opacity=0.85, stroke_width=0)
            fg.move_to(bg.get_center()).align_to(bg, LEFT).shift(RIGHT * 0.1)
            t_top = Text(title, font=FONT, font_size=20, color=col).next_to(bg, UP, buff=0.16)
            pct = f"{val*100:.1f}%" if val >= 0.01 else f"{val*100:.2f}%"
            t_in = Text(f"P(Đúng) = {pct}", font=FONT, font_size=22, color=WHITE).move_to(bg)
            return VGroup(bg, fg, t_top, t_in)

        live_drug = always_redraw(lambda: make_track(2.4, "Kịch bản A: Thuốc cải tiến hợp lý (Prior = 50%)", GREEN, p_drug))
        live_esp = always_redraw(lambda: make_track(-0.6, "Kịch bản B: Năng lực Ngoại cảm / ESP (Prior = 0.1%)", RED, p_esp))
        st = para("Cả hai thí nghiệm đều đạt p = 0.01 (dữ liệu ủng hộ H₁ mạnh gấp 10 lần H₀).\nNhưng hãy xem xác suất HẬU NGHIỆM thay đổi khác nhau thế nào:", 19, WHITE, y=-2.85, w=7.6)

        self.play(FadeIn(live_drug), FadeIn(live_esp), FadeIn(st), run_time=1.3)
        self.wait(1.6)

        # Apply Bayes Factor = 10x to BOTH!
        # Drug: Odds 1:1 * 10 = 10:1 -> 90.9%
        # ESP: Odds 0.001/0.999 * 10 = 0.01 -> 0.99%!
        mark("s2")
        c = swap_cap(self, c, cap("Nhân cùng Bayes Factor = ×10 vào cả hai kịch bản!", 25, BLUE))
        st2 = para("• Thuốc hợp lý: 50% → nhảy vọt lên 90.9% (rất đáng tin!)\n• Ngoại cảm (ESP): 0.10% → chỉ nhích lên 0.99% (vẫn 99% là NGẪU NHIÊN)!", 19, GOLD, y=-2.85, w=7.6)
        self.play(
            p_drug.animate.set_value(10.0 / 11.0),
            p_esp.animate.set_value(0.01 / 1.009),
            Transform(st, st2),
            run_time=3.0,
            rate_func=smooth,
        )
        self.wait(2.0)

        mark("s3")
        box = RoundedRectangle(width=7.8, height=1.6, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("P-value mù hoàn toàn với Prior nên coi 2 kết quả p = 0.01 ngang nhau!\nĐịnh lý Bayes giải thích chính xác: 'Tuyên bố phi thường cần bằng chứng phi thường'!", 19, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.6)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
