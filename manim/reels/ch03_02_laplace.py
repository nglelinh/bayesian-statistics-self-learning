import json, os
import numpy as np
from scipy import stats
from common import *

class LaplaceApprox(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=1.5):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 0.8) if sid in vo_durs else fb
            self.wait(max(0.4, rem))

        c = cap("Xấp xỉ Laplace (Quadratic Approx)", 35, GOLD)
        axes = Axes(x_range=[0, 1.0, 0.2], y_range=[0, 8.5, 2], x_length=7.4, y_length=5.4,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.6, 0])
        n_tr = ValueTracker(6.0)

        def exact_curve():
            n = n_tr.get_value(); k = (2.0/3.0) * n
            return axes.plot(lambda t: stats.beta.pdf(t, k + 1, n - k + 1), x_range=[0.01, 0.99], color=BLUE, stroke_width=4)

        def lap_curve():
            n = n_tr.get_value(); k = (2.0/3.0) * n
            mode = k / n
            H = k / (mode**2) + (n - k) / ((1 - mode)**2)
            sd = np.sqrt(1.0 / H)
            return DashedVMobject(axes.plot(lambda t: stats.norm.pdf(t, mode, sd), x_range=[0.01, 0.99], color=RED, stroke_width=4), num_dashes=26)

        def readout():
            n = int(round(n_tr.get_value())); k = int(round((2.0/3.0)*n))
            mode = k / n
            H = k / (mode**2) + (n - k) / ((1 - mode)**2)
            sd = np.sqrt(1.0 / H)
            return para(f"Cỡ mẫu n = {n} (k = {k})  |  Độ cong H = {H:.1f}\nLaplace: N({mode:.2f}, {sd:.3f}²)", 25, WHITE, y=-3.4)

        self.add(c)
        t0 = start_vo("s1")
        ex_m = always_redraw(exact_curve)
        lp_m = always_redraw(lap_curve)
        rd_m = always_redraw(readout)
        leg = para("Xanh: Beta chính xác   |   Đỏ nét đứt: Gaussian Laplace", 23, DIM, y=4.3)
        self.play(Create(axes), FadeIn(leg), FadeIn(ex_m), FadeIn(lp_m), FadeIn(rd_m), run_time=1.6)
        end_vo("s1", t0)

        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Tăng n từ 6 → 9 → 30 → 75", 35, BLUE))
        self.play(n_tr.animate.set_value(9.0), run_time=1.8, rate_func=smooth)
        self.wait(0.8)
        self.play(n_tr.animate.set_value(30.0), run_time=2.8, rate_func=smooth)
        self.wait(0.8)
        self.play(n_tr.animate.set_value(75.0), run_time=2.8, rate_func=smooth)
        end_vo("s2", t0)

        t0 = start_vo("s3")
        box = RoundedRectangle(width=7.8, height=1.8, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -5.3, 0])
        form = para("θ | y ≈ N(θ_MAP, H⁻¹)   với  H = −ℓ''(θ_MAP)\nRất nhanh, nhưng lệch khi mẫu nhỏ hoặc đa đỉnh!", 24, GOLD, y=-5.3)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        end_vo("s3", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
