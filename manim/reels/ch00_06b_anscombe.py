import json, os
import numpy as np
from common import *

class AnscombeQuartet(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 2.8) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Bộ tứ Anscombe: Đừng bao giờ tin mỗi con số tóm tắt!", 29, GOLD)
        self.add(c)

        # Anscombe datasets
        x1 = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
        y1 = [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]
        y2 = [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]
        y3 = [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]
        x4 = [8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8]
        y4 = [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]

        axes = Axes(x_range=[2, 20, 4], y_range=[2, 14, 3], x_length=7.0, y_length=4.4,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.0, 0])
        reg = axes.plot(lambda x: 3.0 + 0.5 * x, x_range=[3, 19], color=RED, stroke_width=3)

        # S1: Summary stats box (identical across all 4!)
        t0 = start_vo("s1")
        dots = VGroup(*[Dot(axes.c2p(x, y), radius=0.1, color=BLUE) for x, y in zip(x1, y1)])
        st = para("Cả 4 bộ dữ liệu Anscombe đều có: Mean(x)=9, Mean(y)=7.5, r = 0.816, y = 3 + 0.5x!", 22, GOLD, y=-2.0)
        self.play(Create(axes), Create(reg), FadeIn(dots), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Dataset 2 (Curved parabola!)
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Bộ II: Đường Parabol phi tuyến, không phải đường thẳng!", 29, GREEN))
        dots2 = VGroup(*[Dot(axes.c2p(x, y), radius=0.1, color=GREEN) for x, y in zip(x1, y2)])
        st2 = para("Cùng r = 0.816 và cùng đường hồi quy đỏ, nhưng dữ liệu thực là đường cong bậc hai!", 22, GREEN, y=-2.0)
        self.play(Transform(dots, dots2), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: Dataset 3 (1 outlier tilts the regression line!)
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Bộ III: Đúng một ngoại lai kéo lệch cả đường thẳng!", 29, RED))
        dots3 = VGroup(*[Dot(axes.c2p(x, y), radius=0.1, color=RED) for x, y in zip(x1, y3)])
        st3 = para("10 điểm nằm thẳng tắp trên một đường khác — chỉ 1 điểm vọt lên 12.74 đã kéo lệch cả mô hình!", 22, RED, y=-2.0)
        self.play(Transform(dots, dots3), ReplacementTransform(st, st3), run_time=2.5)
        st = st3
        end_vo("s3", t0)

        # S4: Dataset 4 (Vertical x=8 + 1 leverage point at x=19!)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Bộ IV: Một điểm đòn bẩy (x=19) tạo ra tương quan ảo!", 28, GOLD))
        dots4 = VGroup(*[Dot(axes.c2p(x, y), radius=0.1, color=GOLD) for x, y in zip(x4, y4)])
        st4 = para("10 điểm đứng dọc tại x = 8 (không hề có xu hướng), chỉ 1 điểm x = 19 tạo ra r = 0.816!", 22, GOLD, y=-2.0)
        self.play(Transform(dots, dots4), ReplacementTransform(st, st4), run_time=2.5)
        st = st4
        end_vo("s4", t0)

        # S5: Correlation != Causation
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Tương quan r = 0.816 không đồng nghĩa Nhân quả!", 30, BLUE))
        st5 = para("Hệ số Pearson r chỉ đo quan hệ TUYẾN TÍNH — bất lực trước đường cong và nhạy với ngoại lai!", 22, BLUE, y=-2.0)
        self.play(ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s5", t0)

        # S6: Exploratory Data Analysis (EDA) before modeling
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Quy tắc vàng: Luôn vẽ đồ thị (EDA) trước khi fit mô hình", 28, GREEN))
        box_ex = RoundedRectangle(width=7.6, height=1.6, corner_radius=0.2, color=GREEN, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.5, 0])
        ex_txt = para("Trước khi viết code PyMC: luôn vẽ scatter, histogram và kiểm tra ngoại lai\nđể tránh khớp nhầm mô hình tuyến tính vào dữ liệu cong!", 21, WHITE, y=-3.5)
        self.play(FadeIn(box_ex), FadeIn(ex_txt), run_time=2.0)
        end_vo("s6", t0)

        # S7: Spearman rank correlation alternative
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Giải pháp bền vững: Tương quan hạng Spearman & Student-t", 28, BLUE))
        st7 = para("Dùng tương quan hạng Spearman khi quan hệ đơn điệu cong, hoặc likelihood Student-t để kháng ngoại lai!", 22, BLUE, y=-2.0)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing takeaway
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.4, 0])
        form = para("Con số tóm tắt chỉ có giá trị khi đi kèm đồ thị phân phối!\nVẽ trước — Mô hình hóa sau.", 23, GOLD, y=-5.4)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
