import json, os
import numpy as np
from common import *

class BiasVarianceTarget(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.18 (VIDEO 1/2)", "Ước lượng điểm:\nBias, Variance & Tính nhất quán (Consistency)")
        c = cap("Bốn kịch bản Bia bắn: Bias (Độ chệch) vs Variance (Phương sai)", 27, GOLD)
        self.add(c)

        # S1: Bullseye target at center
        t0 = start_vo("s1")
        ctr = np.array([0.0, 1.5, 0.0])
        rings = VGroup(
            Circle(radius=2.2, color=DIM, stroke_width=2).move_to(ctr),
            Circle(radius=1.4, color=BLUE, stroke_width=2.5).move_to(ctr),
            Circle(radius=0.6, color=GOLD, fill_color=GOLD, fill_opacity=0.25, stroke_width=3).move_to(ctr),
        )
        rng = np.random.default_rng(18)
        pts1 = rng.normal([0, 0], 0.25, (18, 2))
        dots = VGroup(*[Dot(ctr + [x, y, 0], radius=0.075, color=GREEN) for x, y in pts1])
        st = para("1) Bias thấp, Variance thấp (Lý tưởng): Các phát bắn tụ khít ngay tâm bia vàng!", 22, GREEN, y=-1.3, w=7.6)
        self.play(Create(rings), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.04), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Low bias, high variance (centered on average, but wildly scattered!)
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("2) Không chệch (Bias = 0) nhưng Phương sai lớn!", 29, BLUE))
        pts2 = rng.normal([0, 0], 0.95, (18, 2))
        dots2 = VGroup(*[Dot(ctr + [np.clip(x,-2.0,2.0), np.clip(y,-2.0,2.0), 0], radius=0.075, color=BLUE) for x, y in pts2])
        st2 = para("Trung bình nằm đúng tâm, nhưng từng lần ước lượng dao động rất mạnh — dễ lệch xa sự thật!", 21, BLUE, y=-1.3, w=7.6)
        self.play(Transform(dots, dots2), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: High bias, low variance (tight cluster off-center)
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("3) Chệch hệ thống (Bias cao) nhưng Phương sai nhỏ!", 28, RED))
        pts3 = rng.normal([1.15, 0.85], 0.22, (18, 2))
        dots3 = VGroup(*[Dot(ctr + [x, y, 0], radius=0.075, color=RED) for x, y in pts3])
        st3 = para("Bắn rất ổn định vào một cụm nhỏ, nhưng lệch hẳn khỏi tâm thật — đây là lỗi hệ thống (Bias)!", 21, RED, y=-1.3, w=7.6)
        self.play(Transform(dots, dots3), ReplacementTransform(st, st3), run_time=2.5)
        st = st3
        end_vo("s3", t0)

        # S4: MSE decomposition: MSE = Bias^2 + Variance!
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Phân rã Sai số Bình phương Trung bình: MSE = Bias² + Var", 27, GOLD))
        box_m = RoundedRectangle(width=7.6, height=1.6, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.1, 0])
        m_txt = para("MSE(θ̂) = E[(θ̂ − θ)²] = Bias(θ̂)² + Var(θ̂)\nMột ước lượng có Bias nhỏ nhưng Var cực thấp vẫn có thể thắng MLE!", 21, WHITE, y=-3.1, w=7.1)
        self.play(FadeIn(box_m), FadeIn(m_txt), run_time=2.0)
        end_vo("s4", t0)

        # S5: Consistency as n -> infinity (shrinks into bullseye!)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Tính Nhất quán (Consistency): Cả Bias & Var → 0 khi n → ∞", 26, GREEN))
        pts5 = rng.normal([0, 0], 0.12, (18, 2))
        dots5 = VGroup(*[Dot(ctr + [x, y, 0], radius=0.07, color=GOLD) for x, y in pts5])
        st5 = para("Ước lượng nhất quán có thể hơi chệch khi n nhỏ (như chia n thay vì n−1), nhưng hội tụ đúng θ khi n → ∞!", 21, GREEN, y=-1.3, w=7.6)
        self.play(Transform(dots, dots5), ReplacementTransform(st, st5), run_time=2.2)
        st = st5
        end_vo("s5", t0)

        # S6: Why sample variance divides by n - 1 (Bessel's correction)
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Ví dụ quen thuộc: Chia cho (n − 1) để khử Bias của s²!", 28, BLUE))
        st6 = para("Chia cho n đánh giá thấp phương sai mẫu nhỏ một chút; chia cho n − 1 làm E[s²] = σ² không chệch!", 21, BLUE, y=-1.3, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: MLE is consistent & asymptotically unbiased
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("MLE nhất quán khi n lớn, nhưng dễ phương sai cao khi n nhỏ!", 26, RED))
        st7 = para("Khi chỉ có vài quan sát, MLE rất dễ overfitting — mở đường cho điều chuẩn & co cụm Bayes!", 21, RED, y=-1.3, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.3, 0])
        form = para("MSE = Bias² + Variance   |   Nhất quán: θ̂ₙ → θ khi n → ∞\nĐừng tôn thờ 'không chệch tuyệt đối' nếu phải trả giá bằng Variance khổng lồ!", 21, GOLD, y=-5.3, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
