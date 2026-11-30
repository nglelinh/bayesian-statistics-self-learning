import json, os, math
from common import *

class BernoulliToBinomial(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 1.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Từ Bernoulli đến Binomial(n, p)", 34, GOLD)
        self.add(c)

        # S1: Single Bernoulli trial
        t0 = start_vo("s1")
        coin = Circle(radius=0.85, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, 3.0, 0])
        coin_t = Text("p = 0.6", font=FONT, font_size=26, color=GOLD).move_to(coin)
        b_1 = RoundedRectangle(width=2.8, height=1.1, corner_radius=0.15, color=GREEN, fill_color=CELL, fill_opacity=0.9).move_to([-2.0, 0.8, 0])
        b_0 = RoundedRectangle(width=2.8, height=1.1, corner_radius=0.15, color=RED, fill_color=CELL, fill_opacity=0.9).move_to([2.0, 0.8, 0])
        t_1 = para("X = 1 (p = 0.6)", 22, GREEN, y=0.8)
        t_0 = para("X = 0 (1−p = 0.4)", 22, RED, y=0.8)
        a1 = Arrow(coin.get_bottom() + LEFT * 0.4, b_1.get_top(), buff=0.1, color=GREEN)
        a0 = Arrow(coin.get_bottom() + RIGHT * 0.4, b_0.get_top(), buff=0.1, color=RED)
        st = para("Một phép thử Bernoulli chỉ trả về 1 (thành công) hoặc 0 (thất bại)", 23, WHITE, y=-0.6)
        self.play(FadeIn(coin), FadeIn(coin_t), Create(a1), Create(a0), FadeIn(b_1), FadeIn(b_0), FadeIn(t_1), FadeIn(t_0), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Binomial tree / paths for n = 4
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Lặp lại n = 4 lần độc lập → Binomial", 32, BLUE))
        axes = Axes(x_range=[-0.5, 4.5, 1], y_range=[0, 0.45, 0.1], x_length=7.2, y_length=3.6,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, -2.9, 0])
        probs = [math.comb(4, k) * (0.6**k) * (0.4**(4-k)) for k in range(5)]
        bars = VGroup()
        lbls = VGroup()
        for k, pr in enumerate(probs):
            h = max(0.05, pr * (3.6 / 0.45))
            r = Rectangle(width=0.9, height=h, color=BLUE, fill_color=BLUE, fill_opacity=0.65)
            r.move_to(axes.c2p(k, 0) + UP * (h / 2))
            bars.add(r)
            lbls.add(Text(f"k={k}\n{pr:.3f}", font=FONT, font_size=18, color=WHITE).next_to(r, UP, buff=0.1))
        st2 = para("Cộng 4 biến Bernoulli: K = X₁ + X₂ + X₃ + X₄ nhận giá trị từ 0 đến 4", 23, BLUE, y=-0.6)
        self.play(Create(axes), LaggedStart(*[FadeIn(b, shift=UP*0.3) for b in bars], lag_ratio=0.2), FadeIn(lbls), ReplacementTransform(st, st2), run_time=3.0)
        st = st2
        end_vo("s2", t0)

        # S3: Combinatorial coefficient C(4, 2) = 6 paths
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Hệ số tổ hợp C(n, k) đếm số đường đi", 32, GOLD))
        st3 = para("Tại k = 2 có C(4, 2) = 6 chuỗi khác nhau (1100, 1010, 0110, ...)", 23, GOLD, y=-0.6)
        self.play(
            bars[2].animate.set_fill(GOLD, opacity=0.9).set_stroke(GOLD, width=4),
            ReplacementTransform(st, st3),
            run_time=2.0
        )
        st = st3
        end_vo("s3", t0)

        # S4: Parameter p shifts the distribution
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Thay đổi p: phân phối nghiêng trái hay phải?", 31, GREEN))
        probs_lo = [math.comb(4, k) * (0.2**k) * (0.8**(4-k)) for k in range(5)]
        bars_lo = VGroup()
        for k, pr in enumerate(probs_lo):
            h = max(0.05, pr * (3.6 / 0.45))
            r = Rectangle(width=0.9, height=h, color=GREEN, fill_color=GREEN, fill_opacity=0.65).move_to(axes.c2p(k, 0) + UP * (h / 2))
            bars_lo.add(r)
        st4 = para("Khi p = 0.2, đỉnh dồn về k = 0 và k = 1; kỳ vọng E[K] = n·p = 0.8", 23, GREEN, y=-0.6)
        self.play(Transform(bars, bars_lo), ReplacementTransform(st, st4), run_time=2.8)
        st = st4
        end_vo("s4", t0)

        # S5: Variance n*p*(1-p)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Kỳ vọng n·p và Phương sai n·p·(1−p)", 32, RED))
        probs_mid = [math.comb(4, k) * (0.5**k) * (0.5**(4-k)) for k in range(5)]
        bars_mid = VGroup()
        for k, pr in enumerate(probs_mid):
            h = max(0.05, pr * (3.6 / 0.45))
            r = Rectangle(width=0.9, height=h, color=RED, fill_color=RED, fill_opacity=0.65).move_to(axes.c2p(k, 0) + UP * (h / 2))
            bars_mid.add(r)
        st5 = para("Độ bất định đạt cực đại khi p = 0.5 vì p(1 − p) = 0.25 lớn nhất!", 23, RED, y=-0.6)
        self.play(Transform(bars, bars_mid), ReplacementTransform(st, st5), run_time=2.5)
        st = st5
        end_vo("s5", t0)


        # S7: Normalizing constant sum = 1
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Kiểm chứng hằng số chuẩn hóa: ∑ P(K = k) = 1", 30, BLUE))
        st7 = para("Theo khai triển nhị thức Newton: ∑ C(n,k)·pᵏ·(1−p)ⁿ⁻ᵏ = (p + 1 − p)ⁿ = 1ⁿ = 1!", 22, BLUE, y=-0.6)
        self.play(ReplacementTransform(st, st7), run_time=2.0)
        st = st7
        end_vo("s7", t0)

        # S8: Common modeling mistakes
        t0 = start_vo("s8")
        c = swap_cap(self, c, cap("Hai lỗi phổ biến: Quên n cố định & Vi phạm độc lập", 28, RED))
        st8 = para("Chỉ dùng Binomial khi số lần thử n cố định trước và các phép thử độc lập cùng p!", 22, RED, y=-0.6)
        self.play(ReplacementTransform(st, st8), run_time=1.8)
        st = st8
        end_vo("s8", t0)

        # S6: Formula lock-in
        t0 = start_vo("s6")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.4, 0])
        form = para("P(K = k) = C(n, k) · pᵏ · (1 − p)ⁿ⁻ᵏ\nE[K] = n·p   |   Var(K) = n·p·(1 − p)", 23, GOLD, y=-5.4)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s6", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
