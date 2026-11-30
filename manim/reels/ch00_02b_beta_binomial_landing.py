import json, os
import numpy as np
from scipy import stats
from common import *

class BetaBinomialLanding(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 1.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Landing Page & Cập nhật Beta–Binomial", 33, GOLD)
        axes = Axes(x_range=[0, 0.5, 0.1], y_range=[0, 14, 4], x_length=7.4, y_length=4.8,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        self.add(c)

        # S1: Same expected value 2, different uncertainty (n=10, p=0.2 vs n=100, p=0.02)
        t0 = start_vo("s1")
        st = para("Cả hai trường hợp đều kỳ vọng 2 lượt chuyển đổi, nhưng cỡ mẫu khác nhau!", 23, WHITE, y=-2.6)
        c1 = axes.plot(lambda x: min(13.5, stats.beta.pdf(x, 3, 9)), x_range=[0.005, 0.495], color=BLUE, stroke_width=4)
        c2 = axes.plot(lambda x: min(13.5, stats.beta.pdf(x, 3, 99)), x_range=[0.005, 0.495], color=GOLD, stroke_width=4)
        self.play(Create(axes), Create(c1), FadeIn(st), run_time=2.5)
        self.play(Create(c2), run_time=2.0)
        end_vo("s1", t0)

        # S2: Prior Beta(2, 8) before data
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Bước 1: Đặt tiên nghiệm Beta(2, 8) quanh 20%", 31, BLUE))
        self.play(FadeOut(c1), FadeOut(c2), run_time=0.6)
        prior_curve = axes.plot(lambda x: min(13.5, stats.beta.pdf(x, 2, 8)), x_range=[0.005, 0.495], color=BLUE, stroke_width=4.5)
        st2 = para("Prior Beta(2, 8): tương đương 2 thành công giả & 8 thất bại giả", 23, BLUE, y=-2.6)
        self.play(Create(prior_curve), ReplacementTransform(st, st2), run_time=2.2)
        st = st2
        end_vo("s2", t0)

        # S3: Likelihood from 20 visitors, 6 conversions -> Binomial peak at 0.30
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Bước 2: Quan sát 20 khách, có 6 chuyển đổi (30%)", 30, GREEN))
        like_curve = axes.plot(lambda x: min(13.5, 11.0 * (x**6) * ((1-x)**14) / ((0.3**6)*(0.7**14))), x_range=[0.005, 0.495], color=GREEN, stroke_width=3.5)
        st3 = para("Dữ liệu 6/20 kéo trọng tâm từ 20% dịch dần sang 30%", 23, GREEN, y=-2.6)
        self.play(Create(like_curve), ReplacementTransform(st, st3), run_time=2.5)
        st = st3
        end_vo("s3", t0)

        # S4: Posterior Beta(8, 22)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Bước 3: Hậu nghiệm Beta(2+6, 8+14) = Beta(8, 22)", 30, GOLD))
        post_curve = axes.plot(lambda x: min(13.5, stats.beta.pdf(x, 8, 22)), x_range=[0.005, 0.495], color=GOLD, stroke_width=5)
        st4 = para("Kỳ vọng hậu nghiệm = 8 / (8 + 22) = 26.7% — nằm giữa prior và dữ liệu!", 23, GOLD, y=-2.6)
        self.play(Create(post_curve), ReplacementTransform(st, st4), run_time=2.5)
        st = st4
        end_vo("s4", t0)

        # S5: More data n=200, k=56 -> sharpens around 28%
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Thêm 200 khách (56 chuyển đổi): Hậu nghiệm sắc nét!", 30, RED))
        post2 = axes.plot(lambda x: min(13.5, stats.beta.pdf(x, 2+56, 8+144)), x_range=[0.005, 0.495], color=RED, stroke_width=5)
        st5 = para("Beta(58, 152): khi n lớn, dữ liệu lấn át hoàn toàn tiên nghiệm ban đầu", 23, RED, y=-2.6)
        self.play(Transform(post_curve, post2), ReplacementTransform(st, st5), run_time=2.5)
        st = st5
        end_vo("s5", t0)


        # S7: Order invariance of sequential updates
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Tính bất biến theo thứ tự: Cập nhật từng người hay gộp cả lô?", 27, GREEN))
        st7 = para("Cập nhật từng lượt click một hay gộp cả 200 lượt một lúc đều ra đúng Beta(58, 152)!", 22, GREEN, y=-2.6)
        self.play(ReplacementTransform(st, st7), run_time=2.0)
        st = st7
        end_vo("s7", t0)

        # S8: Credible interval 95%
        t0 = start_vo("s8")
        c = swap_cap(self, c, cap("Khoảng tin cậy Bayes 95% trên tỷ lệ chuyển đổi", 29, GOLD))
        st8 = para("Từ Beta(58, 152), ta đọc thẳng khoảng tin cậy 95%: p nằm trong khoảng [21.7%, 33.9%]!", 22, GOLD, y=-2.6)
        self.play(ReplacementTransform(st, st8), run_time=2.0)
        st = st8
        end_vo("s8", t0)

        # S6: Conjugate update formula
        t0 = start_vo("s6")
        box = RoundedRectangle(width=7.8, height=1.6, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.0, 0])
        form = para("Beta(α, β) + Binomial(n, k)  →  Beta(α + k, β + n − k)\nChỉ cần cộng số thành công vào α và số thất bại vào β!", 22, GOLD, y=-5.0)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s6", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
