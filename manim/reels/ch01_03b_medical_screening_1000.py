import json, math, os
from common import *


class MedicalScreening1000(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 01 · BÀI 1.3 (VIDEO 2/2)",
            "Nghịch lý Xét nghiệm Bệnh hiếm:\n1.000 người & Ma trận Chấm trực quan",
            "Độ chính xác 95% nhưng Dương tính chỉ có 15.3% mắc bệnh!",
            hold=2.0,
        )

        mark("s1")
        c = cap("1.000 người đi xét nghiệm (tỷ lệ bệnh hiếm = 1%): 1 chấm = 10 người", 22, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        # Clean 10x10 dot grid (100 dots, each dot = 10 people -> 1,000 people!)
        # 1 red dot (10 sick people), 99 green dots (990 healthy people)
        dots = VGroup()
        dx, dy = 0.62, 0.56
        for r in range(10):
            for col_i in range(10):
                idx = r * 10 + col_i
                is_sick = (idx == 0)
                d = Dot([(-4.5 + col_i) * dx, 3.6 - r * dy, 0], radius=0.17, color=RED if is_sick else "#2e6b46")
                dots.add(d)

        st = para("Quần thể 1.000 người (mỗi chấm = 10 người):\nChỉ có 1 chấm ĐỎ (10 người bệnh thật) vs 99 chấm XANH (990 người khỏe mạnh)!", 19, WHITE, y=-2.55, w=7.6)
        self.play(LaggedStart(*[FadeIn(d, scale=1.2) for d in dots], lag_ratio=0.015), FadeIn(st), run_time=1.8)
        self.wait(1.6)

        # Scene 2: Apply 95% accurate test (Sensitivity 90% -> ~9 sick test +, False positive 5% -> ~50 healthy test +!)
        mark("s2")
        c = swap_cap(self, c, cap("Test có độ nhạy 90% & Dương giả 5%: Ai nhận kết quả (+)?", 23, BLUE))

        # Highlight 1 sick dot (9 TP) + 5 healthy dots (50 FP) with glowing GOLD rings!
        fp_indices = [14, 27, 42, 68, 83]
        rings = VGroup()
        rings.add(Circle(radius=0.25, color=GOLD, stroke_width=4).move_to(dots[0]))
        for fi in fp_indices:
            rings.add(Circle(radius=0.25, color=GOLD, stroke_width=4).move_to(dots[fi]))

        st2 = para("• Trong 10 người bệnh thật: ~9 người ra Dương tính THẬT (chấm đỏ viền vàng)\n• Trong 990 người khỏe: 5% × 990 ≈ 50 người ra Dương tính GIẢ (5 chấm xanh viền vàng)!", 19, GOLD, y=-2.55, w=7.6)
        self.play(
            LaggedStart(*[Create(rg) for rg in rings], lag_ratio=0.2),
            *[dots[fi].animate.set_color(GOLD) for fi in fp_indices],
            ReplacementTransform(st, st2),
            run_time=2.2,
        )
        st = st2
        self.wait(1.8)

        # Scene 3: Isolate the 59 positive results -> visual ratio bar 9 vs 50!
        mark("s3")
        c = swap_cap(self, c, cap("Chỉ nhìn nhóm Dương tính (59 người): 50 người là BÁO ĐỘNG GIẢ!", 22, RED))
        bar_tp = Rectangle(width=7.2 * (9 / 59), height=0.95, color=RED, fill_color=RED, fill_opacity=0.88).move_to([-3.6 + 3.6 * (9 / 59), -4.1, 0])
        bar_fp = Rectangle(width=7.2 * (50 / 59), height=0.95, color=GOLD, fill_color=GOLD, fill_opacity=0.82).next_to(bar_tp, RIGHT, buff=0)
        lbl_tp = Text("9 thật", font=FONT, font_size=17, color=WHITE).move_to(bar_tp)
        lbl_fp = Text("50 dương tính giả (84.7%)", font=FONT, font_size=19, color="#0e0e10").move_to(bar_fp)
        res = para("P(Bệnh | Dương tính) = 9 / (9 + 50) = 15.3%!\nKhi tỷ lệ nền (Prior) quá thấp, một lần test dương tính KHÔNG đủ kết luận.", 19, GOLD, y=-5.45, w=7.6)

        self.play(FadeIn(bar_tp), FadeIn(bar_fp), FadeIn(lbl_tp), FadeIn(lbl_fp), FadeIn(res), run_time=1.6)
        self.wait(2.6)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
