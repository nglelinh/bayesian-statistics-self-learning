import json, math, os
import numpy as np
from common import *


class FrequentistVsPlausibility(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 01 · BÀI 1.2 (VIDEO 1/2)",
            "Xác suất là Tần suất hay Độ hợp lý?\nCâu chuyện Chiếc Ô & Sự kiện 1 lần",
            "Vì sao tư duy Bayes tự nhiên hơn trong đời sống",
            hold=2.0,
        )

        # Scene 1: Frequentist = long-run frequency (works for repeatable dice, stuck on 1-time event)
        mark("s1")
        c = cap("Quan điểm Tần suất: Phải lặp lại VÔ HẠN lần!", 26, BLUE)
        self.play(FadeIn(c), run_time=0.5)

        ax = Axes(x_range=[0, 100, 20], y_range=[0, 1.0, 0.25], x_length=7.4, y_length=3.6,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 2.1, 0])
        xl = VGroup(*[Text(str(x), font=FONT, font_size=15, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.12) for x in range(0, 101, 20)])
        ref = DashedLine(ax.c2p(0, 0.5), ax.c2p(100, 0.5), color=GOLD, stroke_width=2.5)
        rng = np.random.default_rng(7)
        flips = rng.binomial(1, 0.5, size=100)
        run_p = np.cumsum(flips) / np.arange(1, 101)
        curve = VMobject(color=BLUE, stroke_width=4).set_points_as_corners([ax.c2p(i + 1, run_p[i]) for i in range(100)])
        t1 = para("Tung đồng xu 100 lần: tần suất mặt Ngửa hội tụ dần về 0.5.\nNhưng còn câu hỏi 'Hôm nay trời có mưa không?' — Hôm nay CHỈ XẢY RA 1 LẦN!", 20, WHITE, y=-0.9, w=7.6)

        self.play(Create(ax), FadeIn(xl), Create(ref), run_time=0.9)
        self.play(Create(curve), FadeIn(t1), run_time=3.0)
        self.wait(1.6)

        # Scene 2: Bayesian = Plausibility updating live as 3 clues arrive!
        mark("s2")
        c = swap_cap(self, c, cap("Quan điểm Bayes: Xác suất = Độ hợp lý cập nhật theo bằng chứng!", 23, GREEN))
        wipe(self, keep=[c], rt=0.5)

        # Live probability gauge bar for P(Mưa hôm nay)
        bar_bg = RoundedRectangle(width=7.2, height=1.1, corner_radius=0.18, color=DIM, fill_color=CELL, fill_opacity=0.95).move_to([0, 2.5, 0])
        p_tr = ValueTracker(0.20)

        def dyn_bar():
            p = p_tr.get_value()
            w = max(0.15, 7.0 * p)
            col = GREEN if p < 0.35 else (GOLD if p < 0.65 else BLUE)
            fill = RoundedRectangle(width=w, height=0.9, corner_radius=0.14, color=col, fill_color=col, fill_opacity=0.82, stroke_width=0)
            fill.move_to(bar_bg.get_center()).align_to(bar_bg, LEFT).shift(RIGHT * 0.1)
            lbl = Text(f"P(Mưa hôm nay) = {int(round(p*100))}%", font=FONT, font_size=26, color=WHITE).move_to(bar_bg)
            return VGroup(fill, lbl)

        live_gauge = always_redraw(dyn_bar)
        clue_box = RoundedRectangle(width=7.4, height=2.4, corner_radius=0.2, color=BLUE, fill_color=CELL, fill_opacity=0.94).move_to([0, -0.6, 0])
        clue_t = para("7:00 sáng — PRIOR (Mùa khô ở TP.HCM):\nThông thường chỉ có 20% khả năng mưa.\n→ Chưa cần mang ô.", 21, WHITE, y=-0.6, w=6.9)

        self.play(FadeIn(bar_bg), FadeIn(live_gauge), FadeIn(clue_box), FadeIn(clue_t), run_time=1.2)
        self.wait(1.6)

        updates = [
            (0.55, GOLD, "7:15 sáng — BẰNG CHỨNG 1: Mở app thời tiết thấy dự báo 60% mưa!\nĐộ hợp lý tăng vọt từ 20% → 55%."),
            (0.82, BLUE, "7:30 sáng — BẰNG CHỨNG 2: Nhìn ra cửa sổ thấy mây đen kịt & gió lạnh!\nĐộ hợp lý nhảy lên 82% → Quyết định: MANG Ô NGAY!"),
            (0.95, RED, "7:40 sáng — BẰNG CHỨNG 3: Nghe tiếng sấm rền phía Tây!\nĐộ hợp lý đạt 95% — không cần 'lặp lại 1.000 ngày hôm nay'!"),
        ]
        for np_val, col, msg in updates:
            self.play(
                p_tr.animate.set_value(np_val),
                clue_box.animate.set_stroke(col, width=3.5),
                Transform(clue_t, para(msg, 21, col, y=-0.6, w=6.9)),
                run_time=2.2,
                rate_func=smooth,
            )
            self.wait(1.6)

        box = RoundedRectangle(width=7.8, height=1.45, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -4.3, 0])
        form = para("Tần suất: Tham số θ cố định, chỉ dữ liệu ngẫu nhiên.\nBayes: Xác suất đo độ hợp lý của MỌI mệnh đề chưa chắc chắn (kể cả θ)!", 20, GOLD, y=-4.3, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
