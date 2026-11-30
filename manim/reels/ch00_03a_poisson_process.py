import json, os, math
import numpy as np
from common import *

class PoissonFromBinomial(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 2.2) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Quá trình Poisson: Đếm sự kiện theo thời gian", 32, GOLD)
        self.add(c)

        # S1: Timeline [0, 1 hour] with random arriving events
        t0 = start_vo("s1")
        line = NumberLine(x_range=[0, 60, 10], length=7.4, color=DIM, include_numbers=False).move_to([0, 2.4, 0])
        num_lbls = VGroup(*[Text(str(x), font=FONT, font_size=18, color=DIM).next_to(line.n2p(x), DOWN, buff=0.15) for x in range(0, 61, 10)])
        rng = np.random.default_rng(42)
        arr_times = sorted(rng.uniform(2, 58, 4))
        dots = VGroup(*[Dot(line.n2p(t), radius=0.13, color=RED) for t in arr_times])
        st = para("Trong 1 giờ (60 phút), sự kiện xảy ra ngẫu nhiên với tốc độ trung bình λ = 3", 23, WHITE, y=0.9)
        self.play(Create(line), FadeIn(num_lbls), FadeIn(st), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(d, scale=1.8) for d in dots], lag_ratio=0.45), run_time=2.5)
        end_vo("s1", t0)

        # S2: Subdivide into n bins -> limit Binomial(n, lambda/n)
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Chia nhỏ khoảng thời gian: Binomial → Poisson", 31, BLUE))
        ticks = VGroup(*[Line(line.n2p(x)+UP*0.2, line.n2p(x)+DOWN*0.2, color=BLUE) for x in range(0, 61, 5)])
        st2 = para("Chia thành n ô cực nhỏ, xác suất mỗi ô là p = λ / n và mỗi ô tối đa 1 sự kiện", 23, BLUE, y=0.9)
        self.play(Create(ticks), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: Poisson PMF bars for lambda = 3
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Phân phối Poisson(λ = 3): P(K = k)", 32, GOLD))
        axes = Axes(x_range=[-0.5, 8.5, 1], y_range=[0, 0.30, 0.1], x_length=7.4, y_length=3.6,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, -2.1, 0])
        lam = 3.0
        probs3 = [math.exp(-lam) * (lam**k) / math.factorial(k) for k in range(9)]
        bars = VGroup(*[
            Rectangle(width=0.6, height=max(0.04, pr * (3.6 / 0.30)), color=GOLD, fill_color=GOLD, fill_opacity=0.75)
            .move_to(axes.c2p(k, 0) + UP * (max(0.04, pr * (3.6 / 0.30)) / 2))
            for k, pr in enumerate(probs3)
        ])
        st3 = para("Tại λ = 3: xác suất k = 2 và k = 3 bằng nhau (~0.224); E[K] = Var(K) = λ!", 23, GOLD, y=-4.5)
        self.play(Create(axes), LaggedStart(*[FadeIn(b, shift=UP*0.3) for b in bars], lag_ratio=0.15), ReplacementTransform(st, st3), run_time=3.0)
        st = st3
        end_vo("s3", t0)

        # S4: Change lambda from 3 to 5
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Khi λ tăng lên 5: đỉnh dịch phải và dải rộng hơn", 31, GREEN))
        probs5 = [math.exp(-5.0) * (5.0**k) / math.factorial(k) for k in range(9)]
        bars5 = VGroup(*[
            Rectangle(width=0.6, height=max(0.04, pr * (3.6 / 0.30)), color=GREEN, fill_color=GREEN, fill_opacity=0.75)
            .move_to(axes.c2p(k, 0) + UP * (max(0.04, pr * (3.6 / 0.30)) / 2))
            for k, pr in enumerate(probs5)
        ])
        st4 = para("Tăng λ = 5: trung bình và phương sai cùng tăng thành 5 (độ lệch chuẩn √5)", 23, GREEN, y=-4.5)
        self.play(Transform(bars, bars5), ReplacementTransform(st, st4), run_time=2.5)
        st = st4
        end_vo("s4", t0)

        # S5: Overdispersion warning
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Cảnh báo thực tế: Quá phân tán (Overdispersion)", 30, RED))
        st5 = para("Poisson ép Var(K) = E[K] = λ. Nếu dữ liệu thực có phương sai > trung bình,\nhãy chuyển sang Negative Binomial thay vì Poisson thuần!", 22, RED, y=-4.5)
        self.play(ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s5", t0)

        # S6: Worked example (sum of independent Poissons)
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Tính cộng của Poisson: Ghép nhiều khung giờ", 30, BLUE))
        st6 = para("Nếu mỗi giờ có λ = 3, thì trong 2 giờ độc lập số sự kiện sẽ theo Poisson(3 + 3 = 6)!", 22, BLUE, y=-4.5)
        self.play(ReplacementTransform(st, st6), run_time=2.0)
        st = st6
        end_vo("s6", t0)

        # S7: Normalizing constant e^-lambda
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Hằng số chuẩn hóa e⁻λ từ chuỗi Taylor", 30, GOLD))
        st7 = para("Tổng ∑ λᵏ/k! từ 0 đến ∞ bằng đúng e^λ — nhân thêm e⁻λ đảm bảo tổng xác suất = 1!", 22, GOLD, y=-4.5)
        self.play(ReplacementTransform(st, st7), run_time=2.0)
        st = st7
        end_vo("s7", t0)

        # S8: Formula lock-in
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.8, 0])
        form = para("P(K = k) = e⁻λ · λᵏ / k!   |   E[K] = Var(K) = λ", 24, GOLD, y=-5.8)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
