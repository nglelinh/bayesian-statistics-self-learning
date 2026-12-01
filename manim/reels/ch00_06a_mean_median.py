import json, os
import numpy as np
from common import *

class MeanMedianOutlier(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Mean vs Median & Độ lệch chuẩn trước Ngoại lai", 30, GOLD)
        self.add(c)

        # S1: 7 salaries (5..11) on number line
        t0 = start_vo("s1")
        line = NumberLine(x_range=[0, 50, 10], length=7.4, color=DIM, include_numbers=False).move_to([0, 1.8, 0])
        lbls = VGroup(*[Text(str(x), font=FONT, font_size=18, color=DIM).next_to(line.n2p(x), DOWN, buff=0.15) for x in range(0, 51, 10)])
        pts = [5, 7, 8, 9, 10, 11, 13]
        dots = VGroup(*[Dot(line.n2p(x), radius=0.13, color=BLUE) for x in pts])
        st = para("7 mức lương (triệu/tháng): [5, 7, 8, 9, 10, 11, 13] — phân bố đều quanh 9", 22, WHITE, y=-0.4)
        self.play(Create(line), FadeIn(lbls), LaggedStart(*[FadeIn(d, scale=1.5) for d in dots], lag_ratio=0.15), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Mean = 9.0, Median = 9.0 coincide
        t0 = start_vo("s2")
        mean_m = Triangle(color=RED, fill_color=RED, fill_opacity=0.9).scale(0.18).move_to(line.n2p(9) + UP * 0.45)
        med_m = Square(color=GREEN, fill_color=GREEN, fill_opacity=0.9).scale(0.14).move_to(line.n2p(9) + UP * 0.9)
        st2 = para("Khi chưa có ngoại lai: Trung bình (đỏ) = 9.0 và Trung vị (xanh) = 9.0 trùng khít!", 22, GOLD, y=-0.4)
        self.play(FadeIn(mean_m), FadeIn(med_m), ReplacementTransform(st, st2), run_time=2.0)
        st = st2
        end_vo("s2", t0)

        # S3: Drag the 7th point from 13 to 48 -> Mean jumps to 14.0, Median stays 9.0!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Kéo 1 ngoại lai lên 48: Mean nhảy vọt, Median đứng yên!", 29, RED))
        st3 = para("Người thứ 7 tăng từ 13 lên 48: Trung bình vọt lên 14.0, còn Trung vị vẫn là 9.0!", 22, RED, y=-0.4)
        self.play(
            dots[-1].animate.move_to(line.n2p(48)).set_color(RED),
            mean_m.animate.move_to(line.n2p(14.0) + UP * 0.45),
            ReplacementTransform(st, st3),
            run_time=3.0, rate_func=smooth
        )
        st = st3
        end_vo("s3", t0)

        # S4: SD vs IQR
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Độ lệch chuẩn (SD) vs Khoảng tứ phân vị (IQR)", 30, BLUE))
        iqr_bar = Line(line.n2p(7)+DOWN*0.5, line.n2p(11)+DOWN*0.5, color=GREEN, stroke_width=8)
        st4 = para("SD tăng vọt từ 2.6 lên 15.2 vì bình phương sai số; còn IQR = Q₃ − Q₁ = 11 − 7 = 4 không đổi!", 22, BLUE, y=-1.6)
        self.play(Create(iqr_bar), ReplacementTransform(st, st4), run_time=2.2)
        st = st4
        end_vo("s4", t0)

        # S5: Skewed distribution: Mean pulled toward tail
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Phân phối lệch phải: Mean luôn bị kéo về phía đuôi", 29, GOLD))
        st5 = para("Trong dữ liệu thu nhập hay thời gian chờ lệch phải: Mean > Median; chỉ có Median giữ tâm thực!", 22, GOLD, y=-1.6)
        self.play(ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s5", t0)

        # S6: Bayesian Posterior Summary (Mean, Median, HDI)
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Ứng dụng Bayes: Tóm tắt mẫu MCMC hậu nghiệm", 30, GREEN))
        box_ex = RoundedRectangle(width=7.6, height=1.7, corner_radius=0.2, color=GREEN, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.2, 0])
        ex_txt = para("Từ 4.000 mẫu MCMC hậu nghiệm: ta báo cáo đồng thời Posterior Mean,\nPosterior Median, SD và khoảng tin cậy 95% (ETI hoặc HDI)!", 21, WHITE, y=-3.2)
        self.play(FadeIn(box_ex), FadeIn(ex_txt), run_time=2.0)
        end_vo("s6", t0)

        # S7: Coefficient of Variation / Z-score
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Chuẩn hóa Z-score: Đưa mọi thang đo về cùng đơn vị", 29, BLUE))
        st7 = para("Z = (x − μ) / σ cho biết điểm dữ liệu cách trung bình bao nhiêu độ lệch chuẩn!", 22, BLUE, y=-1.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.2, 0])
        form = para("Dữ liệu đối xứng: dùng Mean & SD\nDữ liệu lệch / có ngoại lai: dùng Median & IQR!", 23, GOLD, y=-5.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
