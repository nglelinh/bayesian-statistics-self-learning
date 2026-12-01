import json, os, math
import numpy as np
from common import *

class PythonMonteCarlo(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.8) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Mô phỏng Monte Carlo trong Python: Đổi Tích phân thành Lấy mẫu", 28, GOLD)
        self.add(c)

        # S1: Unit square [0,1]x[0,1] + quarter circle
        t0 = start_vo("s1")
        sq = Square(side_length=4.4, color=DIM, fill_color=CELL, fill_opacity=0.8).move_to([0, 1.4, 0])
        arc = Arc(radius=4.4, start_angle=0, angle=PI/2, color=GOLD, stroke_width=4).shift(sq.get_corner(DL))
        st = para("Bài toán kinh điển: Ném ngẫu nhiên điểm vào hình vuông đơn vị để đo diện tích 1/4 hình tròn", 22, WHITE, y=-1.5)
        self.play(Create(sq), Create(arc), FadeIn(st), run_time=2.0)
        end_vo("s1", t0)

        # S2: Throw 80 random darts -> inside (GREEN) vs outside (RED)
        t0 = start_vo("s2")
        rng = np.random.default_rng(123)
        xs, ys = rng.uniform(0, 1, 80), rng.uniform(0, 1, 80)
        origin = sq.get_corner(DL)
        dots = VGroup()
        inside = 0
        for x, y in zip(xs, ys):
            ok = (x*x + y*y <= 1.0)
            inside += int(ok)
            dots.add(Dot(origin + RIGHT*(x*4.4) + UP*(y*4.4), radius=0.06, color=GREEN if ok else RED))
        pi_est = 4.0 * inside / 80
        st2 = para(f"Sau 80 chấm: {inside}/80 nằm trong cung tròn → π ≈ 4 × {inside}/80 = {pi_est:.2f}", 23, GREEN, y=-1.5)
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.03), ReplacementTransform(st, st2), run_time=3.2)
        st = st2
        end_vo("s2", t0)

        # S3: Convergence plot as N goes from 100 to 10,000
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Tăng N từ 80 lên 10.000: Ước lượng hội tụ về π = 3.1416", 29, BLUE))
        axes = Axes(x_range=[0, 4, 1], y_range=[2.6, 3.6, 0.2], x_length=7.0, y_length=2.8,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, -3.5, 0])
        pi_line = DashedLine(axes.c2p(0, math.pi), axes.c2p(4, math.pi), color=GOLD, stroke_width=3)
        ns = np.logspace(1.5, 4, 40).astype(int)
        est_y = []
        for n in ns:
            u, v = rng.uniform(0, 1, n), rng.uniform(0, 1, n)
            est_y.append(float(np.clip(4.0 * np.mean(u*u + v*v <= 1.0), 2.65, 3.55)))
        conv = VMobject(color=BLUE, stroke_width=3.5).set_points_as_corners([axes.c2p(i * 4 / 39, est_y[i]) for i in range(40)])
        st3 = para("Sai số giảm theo 1/√N: tại N = 10.000, đường xanh bám sát vạch vàng 3.1416!", 22, BLUE, y=-1.5)
        self.play(Create(axes), Create(pi_line), Create(conv), ReplacementTransform(st, st3), run_time=3.0)
        st = st3
        end_vo("s3", t0)

        # S4: Same trick for Bayesian Posterior Expectation E[g(theta) | y]
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Ứng dụng Bayes: Tính mọi kỳ vọng hậu nghiệm từ mẫu!", 28, GOLD))
        st4 = para("Tích phân ∫ g(θ)·p(θ|y)dθ khó giải tay → chỉ cần rút N mẫu θ⁽ⁱ⁾ và lấy trung bình g(θ⁽ⁱ⁾)!", 22, GOLD, y=-1.5)
        self.play(ReplacementTransform(st, st4), run_time=2.0)
        st = st4
        end_vo("s4", t0)

        # S5: Posterior Predictive Simulation
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Sinh dữ liệu dự báo (Posterior Predictive) trong 2 bước", 28, GREEN))
        st5 = para("Bước 1: rút θ ~ posterior. Bước 2: rút y_mới ~ likelihood(θ) → ra ngay phân phối dự báo!", 22, GREEN, y=-1.5)
        self.play(ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s5", t0)

        # S6: Monte Carlo works even in 1000 dimensions!
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Tại sao không chia lưới ở 100 chiều? Lời nguyền chiều!", 28, RED))
        st6 = para("Chia lưới 10 điểm mỗi chiều ở 100 chiều cần 10¹⁰⁰ điểm (bất khả thi); Monte Carlo chỉ cần vài nghìn mẫu!", 21, RED, y=-1.5)
        self.play(ReplacementTransform(st, st6), run_time=2.0)
        st = st6
        end_vo("s6", t0)

        # S7: Standard error MCSE
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Kiểm soát sai số mô phỏng bằng MCSE = SD / √ESS", 29, BLUE))
        st7 = para("Luôn kiểm tra MCSE (Monte Carlo Standard Error) để chắc chắn kết quả đủ chính xác!", 22, BLUE, y=-1.5)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.3, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.6, 0])
        form = para("∫ g(θ)p(θ|y) dθ  ≈  (1/N) · ∑ g(θ⁽ⁱ⁾)   (với θ⁽ⁱ⁾ ~ p(θ|y))", 23, GOLD, y=-5.6)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
