import json, math, os
from common import *


class DutchBookCoherence(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 01 · BÀI 1.2 (VIDEO 2/2)",
            "Nghịch lý Dutch Book:\nNiềm tin bất nhất = Chắc chắn thua tiền!",
            "Vì sao độ hợp lý bắt buộc tuân theo tiên đề xác suất",
            hold=2.0,
        )

        mark("s1")
        c = cap("Nếu bạn đặt niềm tin bất nhất: P(Mưa) + P(Không mưa) > 1", 23, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        b_left = RoundedRectangle(width=3.7, height=2.1, corner_radius=0.18, color=BLUE, fill_color=CELL, fill_opacity=0.94).move_to([-2.0, 3.3, 0])
        t_left = para("Vé 1: 'Trời Mưa'\nBạn tin 60%\n→ Sẵn sàng mua giá\n60đ (thắng nhận 100đ)", 18, BLUE, x=-2.0, y=3.3, w=3.3)
        b_right = RoundedRectangle(width=3.7, height=2.1, corner_radius=0.18, color=GREEN, fill_color=CELL, fill_opacity=0.94).move_to([2.0, 3.3, 0])
        t_right = para("Vé 2: 'Không Mưa'\nBạn cũng tin 60%!\n→ Sẵn sàng mua giá\n60đ (thắng nhận 100đ)", 18, GREEN, x=2.0, y=3.3, w=3.3)
        sum_b = RoundedRectangle(width=7.4, height=1.05, corner_radius=0.16, color=RED, fill_color="#2a1216", fill_opacity=0.95).move_to([0, 1.15, 0])
        sum_t = para("Tổng tiền bạn bỏ ra mua CẢ 2 VÉ = 60đ + 60đ = 120đ!", 22, RED, y=1.15, w=7.0)

        self.play(FadeIn(b_left), FadeIn(t_left), FadeIn(b_right), FadeIn(t_right), run_time=1.6)
        self.play(FadeIn(sum_b), FadeIn(sum_t), run_time=1.0)
        self.wait(1.6)

        # Scene 2: Test BOTH possible realities!
        mark("s2")
        c = swap_cap(self, c, cap("Kiểm tra cả 2 kịch bản thực tế: Bạn đều LỖ CHẮC 20đ!", 25, RED))

        case1 = RoundedRectangle(width=7.4, height=1.55, corner_radius=0.18, color=BLUE, fill_color=CELL, fill_opacity=0.94).move_to([0, -0.8, 0])
        c1_t = para("Kịch bản A — Trời MƯA thật:\nVé 1 thắng +100đ, Vé 2 mất trắng 0đ  ⇒  Lãi ròng = 100 − 120 = −20đ!", 19, BLUE, y=-0.8, w=7.0)
        case2 = RoundedRectangle(width=7.4, height=1.55, corner_radius=0.18, color=GREEN, fill_color=CELL, fill_opacity=0.94).move_to([0, -2.75, 0])
        c2_t = para("Kịch bản B — Trời KHÔNG MƯA:\nVé 2 thắng +100đ, Vé 1 mất trắng 0đ  ⇒  Lãi ròng = 100 − 120 = −20đ!", 19, GREEN, y=-2.75, w=7.0)

        self.play(FadeIn(case1, shift=RIGHT*0.3), FadeIn(c1_t), run_time=1.4)
        self.wait(1.4)
        self.play(FadeIn(case2, shift=RIGHT*0.3), FadeIn(c2_t), run_time=1.4)
        self.wait(1.6)

        # Scene 3: Theorem lock-in (Ramsey / de Finetti / Cox)
        mark("s3")
        box = RoundedRectangle(width=7.8, height=1.7, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("Định lý Dutch Book (Ramsey & de Finetti):\nCách DUY NHẤT không bao giờ bị gài kèo lỗ chắc là niềm tin phải tuân đúng\ncác tiên đề xác suất: P(A) + P(¬A) = 1 và cập nhật bằng Định lý Bayes!", 19, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        self.wait(2.8)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
