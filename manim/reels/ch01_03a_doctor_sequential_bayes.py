import json, math, os
from common import *


class DoctorSequentialBayes(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 01 · BÀI 1.3 (VIDEO 1/2)",
            "Bác sĩ Chẩn đoán Bệnh bằng Bayes:\nCập nhật Niềm tin qua từng Triệu chứng",
            "Cảm cúm (50%) · COVID-19 (30%) · Viêm phổi (20%)",
            hold=2.0,
        )

        mark("s1")
        c = cap("Bước 1 — PRIOR: Trước khi hỏi sâu (chỉ thấy sốt & ho khan)", 23, BLUE)
        self.play(FadeIn(c), run_time=0.5)

        # Horizontal live probability bars for 3 diseases
        p1, p2, p3 = ValueTracker(0.50), ValueTracker(0.30), ValueTracker(0.20)
        labels = ["Cảm cúm", "COVID-19", "Viêm phổi"]
        cols = [BLUE, GOLD, RED]
        ys = [2.6, 0.9, -0.8]

        def make_bars():
            g = VGroup()
            vals = [p1.get_value(), p2.get_value(), p3.get_value()]
            for lbl, col, y, v in zip(labels, cols, ys, vals):
                bg = RoundedRectangle(width=5.4, height=0.85, corner_radius=0.14, color=DIM, fill_color=CELL, fill_opacity=0.95).move_to([0.9, y, 0])
                w = max(0.08, 5.2 * v)
                fg = RoundedRectangle(width=w, height=0.68, corner_radius=0.10, color=col, fill_color=col, fill_opacity=0.85, stroke_width=0)
                fg.move_to(bg.get_center()).align_to(bg, LEFT).shift(RIGHT * 0.1)
                name_t = Text(lbl, font=FONT, font_size=21, color=col).move_to([-2.95, y, 0])
                pct_t = Text(f"{v*100:.1f}%", font=FONT, font_size=21, color=WHITE).move_to([0.9, y, 0])
                g.add(bg, fg, name_t, pct_t)
            return g

        live_bars = always_redraw(make_bars)
        info = para("Dựa trên kinh nghiệm mùa dịch (Prior):\nCảm cúm 50%  |  COVID-19 30%  |  Viêm phổi 20%", 20, WHITE, y=-2.75, w=7.6)
        self.play(FadeIn(live_bars), FadeIn(info), run_time=1.2)
        self.wait(1.6)

        # Evidence 1: Loss of smell -> Likelihoods: Flu=0.10, COVID=0.80, Pneumonia=0.05
        # Unnorm: 0.05, 0.24, 0.01 -> sum=0.30 -> Post: 16.7%, 80.0%, 3.3%
        mark("s2")
        c = swap_cap(self, c, cap("Bước 2 — BẰNG CHỨNG 1: Bệnh nhân bị MẤT KHỨU GIÁC!", 24, GOLD))
        ev1 = para("Likelihood P(Mất khứu giác | Bệnh):  Cúm 10%  |  COVID 80%  |  Viêm phổi 5%\nNhân Prior × Likelihood rồi chuẩn hóa → COVID-19 vọt từ 30% lên 80.0%!", 19, GOLD, y=-2.75, w=7.6)
        self.play(
            p1.animate.set_value(0.05 / 0.30),
            p2.animate.set_value(0.24 / 0.30),
            p3.animate.set_value(0.01 / 0.30),
            Transform(info, ev1),
            run_time=2.8,
            rate_func=smooth,
        )
        self.wait(1.8)

        # Evidence 2: Positive rapid COVID test (Sensitivity=90%, False Positive=2%)
        # Unnorm: Flu = 0.1667*0.02=0.00333, COVID = 0.80*0.90=0.72, Pneu = 0.0333*0.02=0.00067
        # Sum = 0.724 -> Post: 0.46%, 99.45%, 0.09%
        mark("s3")
        c = swap_cap(self, c, cap("Bước 3 — BẰNG CHỨNG 2: Test nhanh COVID Dương tính (+)!", 23, GREEN))
        ev2 = para("Hậu nghiệm 80% trở thành Prior mới cho xét nghiệm (Độ nhạy 90%, Dương giả 2%)!\nSau cập nhật tuần tự lần 2: COVID-19 đạt 99.4% → Chẩn đoán chắc chắn!", 19, GREEN, y=-2.75, w=7.6)
        self.play(
            p1.animate.set_value(0.00333 / 0.724),
            p2.animate.set_value(0.72 / 0.724),
            p3.animate.set_value(0.00067 / 0.724),
            Transform(info, ev2),
            run_time=2.8,
            rate_func=smooth,
        )
        self.wait(1.8)

        box = RoundedRectangle(width=7.8, height=1.45, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.0, 0])
        form = para("Cập nhật tuần tự (Sequential Updating):\nMỗi triệu chứng mới nhân thêm 1 lớp Likelihood — không cần tính lại từ đầu!", 19, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
