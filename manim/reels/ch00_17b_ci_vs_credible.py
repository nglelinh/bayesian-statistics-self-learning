import json, os
import numpy as np
from common import *

class CiVsCredibleInterval(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.17 (VIDEO 2/2)", "Khoảng Tin cậy Cổ điển (CI) vs\nKhoảng Tin cậy Bayes (Credible Interval)")
        c = cap("95% Confidence Interval vs 95% Credible Interval", 29, GOLD)
        self.add(c)

        # S1: 12 repeated 95% CIs around fixed true theta = 0
        t0 = start_vo("s1")
        true_v = DashedLine([0, 4.1, 0], [0, -0.5, 0], color=GOLD, stroke_width=3.5)
        rng = np.random.default_rng(17)
        segs = VGroup()
        for i in range(12):
            m = float(rng.normal(0, 0.55))
            lo, hi = m - 1.1, m + 1.1
            hit = (lo <= 0 <= hi)
            y = 3.8 - i * 0.36
            col = GREEN if hit else RED
            ln = Line([lo, y, 0], [hi, y, 0], color=col, stroke_width=4)
            dt = Dot([m, y, 0], radius=0.06, color=col)
            segs.add(VGroup(ln, dt))
        st = para("Cổ điển: θ cố định (vạch vàng), khoảng CI chạy ngẫu nhiên qua từng mẫu — 95% số khoảng bắt trúng θ!", 21, WHITE, y=-1.2, w=7.6)
        self.play(Create(true_v), LaggedStart(*[FadeIn(s) for s in segs], lag_ratio=0.12), FadeIn(st), run_time=3.0)
        end_vo("s1", t0)

        # S2: Why 95% CI does NOT mean "95% probability theta is inside this interval"!
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Bẫy diễn giải CI: Với 1 khoảng cố định, θ hoặc ở trong hoặc ở ngoài!", 26, RED))
        st2 = para("Một khi đã tính ra khoảng [1.2, 3.8], cổ điển xem θ là hằng số → xác suất 95% thuộc về QUY TRÌNH!", 21, RED, y=-1.2, w=7.6)
        self.play(ReplacementTransform(st, st2), run_time=2.0)
        st = st2
        end_vo("s2", t0)

        # S3: Bayesian Credible Interval: data fixed, theta is a random variable!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Khoảng Bayes (Credible Interval): Dữ liệu cố định, θ có phân phối!", 26, BLUE))
        st3 = para("Bayes cho phép nói thẳng: 'Với dữ liệu đã thấy, có 95% xác suất tham số θ nằm trong [a, b]!'", 21, BLUE, y=-1.2, w=7.6)
        self.play(ReplacementTransform(st, st3), run_time=2.0)
        st = st3
        end_vo("s3", t0)

        # S4: ETI vs HDI inside Bayesian Credible Interval
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Hai cách cắt khoảng Bayes: ETI (2.5%–97.5%) vs HDI (ngắn nhất)", 26, GOLD))
        box_m = RoundedRectangle(width=7.6, height=1.6, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -2.9, 0])
        m_txt = para("ETI cắt đều 2.5% hai đuôi; HDI chọn miền mật độ cao nhất (ngắn nhất).\nVới phân phối lệch mạnh, HDI luôn trung thực hơn ETI!", 21, WHITE, y=-2.9, w=7.1)
        self.play(FadeIn(box_m), FadeIn(m_txt), run_time=2.0)
        end_vo("s4", t0)

        # S5: Prior regularizes small-sample Credible Intervals
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Khi mẫu nhỏ: Prior giúp khoảng Bayes tránh các giá trị vô lý!", 26, GREEN))
        st5 = para("CI cổ điển ở mẫu nhỏ có thể cho khoảng tỷ lệ [−5%, 108%]; khoảng Bayes luôn tôn trọng miền hợp lệ!", 21, GREEN, y=-1.2, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=1.8)
        st = st5
        end_vo("s5", t0)

        # S6: Prediction Interval vs Credible Interval for mean
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Đừng nhầm Khoảng hậu nghiệm của μ với Khoảng dự báo y_mới!", 26, BLUE))
        st6 = para("Khoảng cho trung bình μ co về 0 khi n → ∞; nhưng khoảng dự báo y_mới luôn còn độ rộng nhiễu σ!", 21, BLUE, y=-1.2, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: When both intervals agree numerically
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Khi n lớn & Prior yếu: CI và Credible Interval hội tụ về nhau!", 26, GOLD))
        st7 = para("Về số học chúng gần trùng nhau khi n lớn, nhưng diễn giải xác suất trực tiếp chỉ thuộc về Bayes!", 21, GOLD, y=-1.2, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.2, 0])
        form = para("95% CI: 95% khoảng lặp lại bắt trúng θ cố định\n95% Credible Interval: P(θ ∈ [a, b] | Dữ liệu) = 95%!", 21, GOLD, y=-5.2, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
