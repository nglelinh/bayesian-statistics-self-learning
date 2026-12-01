import json, os
from common import *

class PmfVsPdfParadox(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.5) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("PMF vs PDF: Tại sao P(X = 0.5) lại bằng đúng 0?", 30, GOLD)
        self.add(c)

        # S1: Discrete PMF (bars with finite probability)
        t0 = start_vo("s1")
        ax_l = Axes(x_range=[0, 5, 1], y_range=[0, 0.6, 0.2], x_length=3.3, y_length=3.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([-2.0, 1.3, 0])
        ax_r = Axes(x_range=[0, 1, 0.2], y_range=[0, 1.6, 0.5], x_length=3.3, y_length=3.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([2.0, 1.3, 0])
        bars = VGroup(*[
            Rectangle(width=0.45, height=h*3.2/0.6, color=BLUE, fill_color=BLUE, fill_opacity=0.8)
            .move_to(ax_l.c2p(k, 0) + UP*(h*3.2/1.2))
            for k, h in [(1, 0.2), (2, 0.5), (3, 0.2), (4, 0.1)]
        ])
        pdf_l = ax_r.plot(lambda x: 1.0, x_range=[0, 1], color=GOLD, stroke_width=4)
        st = para("Bên trái là PMF rời rạc (tổng cột = 1); bên phải là PDF liên tục trên đoạn [0, 1]!", 22, WHITE, y=-1.6)
        self.play(Create(ax_l), Create(ax_r), FadeIn(bars), Create(pdf_l), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Shrink interval [0.4, 0.6] -> [0.49, 0.51] -> single point 0.5
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Thu hẹp khoảng [0.5 − ε, 0.5 + ε] khi ε → 0", 30, RED))
        a_wide = ax_r.get_area(pdf_l, x_range=[0.3, 0.7], color=RED, opacity=0.55)
        st2 = para("Xác suất rơi vào [0.3, 0.7] bằng diện tích chiều rộng 0.4 × cao 1 = 0.40...", 22, RED, y=-1.6)
        self.play(FadeIn(a_wide), ReplacementTransform(st, st2), run_time=2.0)
        st = st2
        a_thin = ax_r.get_area(pdf_l, x_range=[0.48, 0.52], color=RED, opacity=0.85)
        st3 = para("Thu hẹp còn [0.48, 0.52]: diện tích còn 0.04; thu về đúng điểm 0.5: chiều rộng bằng 0 → xác suất = 0!", 21, RED, y=-1.6)
        self.play(Transform(a_wide, a_thin), ReplacementTransform(st, st3), run_time=2.5)
        st = st3
        end_vo("s2", t0)

        # S3: Paradox resolved: probability is NOT zero for an interval, only for a single exact real number
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Giải mã nghịch lý: Có vô hạn điểm nên mỗi điểm chiếm 0", 28, GREEN))
        st4 = para("Xác suất bằng 0 không có nghĩa là bất khả thi — một điểm đơn lẻ có độ đo chiều dài bằng 0!", 22, GREEN, y=-1.6)
        self.play(ReplacementTransform(st, st4), run_time=2.0)
        st = st4
        end_vo("s3", t0)

        # S4: Physics analogy: Linear Mass Density (g/cm) vs Mass (g)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Liên hệ Vật lý: Mật độ khối lượng (g/cm) vs Khối lượng (g)", 27, BLUE))
        st5 = para("Một thanh kim loại nặng 10g/cm: một lát cắt dày 0 cm nặng 0g, nhưng đoạn 2 cm nặng 20g!", 22, BLUE, y=-1.6)
        self.play(ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s4", t0)

        # S5: Units of PDF = 1 / [unit of X]
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Thứ nguyên của PDF f(x) là 1 / đơn vị của X!", 30, GOLD))
        st6 = para("Vì f(x)·dx là xác suất (không thứ nguyên), nếu X đo bằng mét thì f(x) có đơn vị là 1/mét!", 22, GOLD, y=-1.6)
        self.play(ReplacementTransform(st, st6), run_time=2.0)
        st = st6
        end_vo("s5", t0)

        # S6: CDF F(x) = integral_{-inf}^x f(t) dt
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Hàm phân phối tích lũy CDF: F(x) = P(X ≤ x)", 30, GREEN))
        st7 = para("Đạo hàm của CDF chính là PDF, và P(a ≤ X ≤ b) = F(b) − F(a) luôn đọc trực tiếp từ hiệu CDF!", 21, GREEN, y=-1.6)
        self.play(ReplacementTransform(st, st7), run_time=2.0)
        st = st7
        end_vo("s6", t0)

        # S7: Continuous Likelihood is a density, not probability!
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Trong Bayes: Hàm hợp lý liên tục f(y|θ) là mật độ!", 29, BLUE))
        st8 = para("Khi tính Bayes trên dữ liệu liên tục, ta nhân trực tiếp mật độ f(y|θ)·p(θ) rồi chuẩn hóa tích phân!", 21, BLUE, y=-1.6)
        self.play(ReplacementTransform(st, st8), run_time=1.8)
        st = st8
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -4.8, 0])
        form = para("PMF: P(X = x) ∈ [0, 1]   |   PDF: P(X = x) = 0,  P(a ≤ X ≤ b) = ∫ₐᵇ f(x)dx\nLuôn lấy tích phân trên một khoảng để đọc xác suất liên tục!", 22, GOLD, y=-4.8)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
