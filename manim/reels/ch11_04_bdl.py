import json, os
import numpy as np
from common import *

XS = np.linspace(-3.2, 3.2, 110)
rng = np.random.default_rng(114)
X_TR = np.concatenate([np.linspace(-2.1, -0.7, 10), np.linspace(0.7, 2.1, 10)])
Y_TR = np.sin(1.8 * X_TR) + rng.normal(0, 0.14, len(X_TR))

def K(a, b, l=0.65):
    return np.exp(-0.5 * (a[:, None] - b[None, :])**2 / (l**2))

Koo = K(X_TR, X_TR) + 0.04 * np.eye(len(X_TR))
Kso = K(XS, X_TR); Kss = K(XS, XS) + 1e-6 * np.eye(len(XS))
MU = Kso @ np.linalg.solve(Koo, Y_TR)
COV = Kss - Kso @ np.linalg.solve(Koo, Kso.T)
EPI = np.sqrt(np.maximum(np.diag(COV), 0))
ALEA = 0.15
DRAWS = [rng.multivariate_normal(MU, COV) for _ in range(5)]

class BdlUncertainty(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=1.5):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 0.8) if sid in vo_durs else fb
            self.wait(max(0.4, rem))

        c = cap("Học sâu Bayes: Aleatoric vs. Epistemic", 34, GOLD)
        axes = Axes(x_range=[-3.3, 3.3, 1], y_range=[-2.6, 2.6, 1], x_length=7.4, y_length=4.8,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        dots = VGroup(*[Dot(axes.c2p(x, y), radius=0.07, color=WHITE) for x, y in zip(X_TR, Y_TR)])
        self.add(c)

        # S1: Show 5 ensemble/MC Dropout curves fanning out in gap
        t0 = start_vo("s1")
        self.play(Create(axes), FadeIn(dots), run_time=1.1)
        curve_cols = [BLUE, GOLD, GREEN, RED, "#c084fc"]
        ens_curves = VGroup(*[
            VMobject(color=curve_cols[j], stroke_width=2.8, stroke_opacity=0.85).set_points_as_corners(
                [axes.c2p(XS[i], np.clip(DRAWS[j][i], -2.5, 2.5)) for i in range(len(XS))]
            ) for j in range(5)
        ])
        self.play(LaggedStart(*[Create(crv) for crv in ens_curves], lag_ratio=0.3), run_time=3.2)
        end_vo("s1", t0)

        # S2: Scanning probe across data -> gap -> out-of-distribution
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Quét đầu vào x: bất định Epistemic tăng vọt ở vùng trống!", 29, RED))
        x_tr = ValueTracker(-1.5)
        probe = always_redraw(lambda: DashedLine(
            axes.c2p(x_tr.get_value(), -2.4), axes.c2p(x_tr.get_value(), 2.4), color=GOLD, stroke_width=3.5
        ))
        def rd_box():
            xv = x_tr.get_value()
            idx = int(np.argmin(np.abs(XS - xv)))
            ep = EPI[idx]
            zone = "Vùng có dữ liệu" if (0.65 <= abs(xv) <= 2.15) else "VÙNG TRỐNG / NGOÀI PHÂN PHỐI!"
            col = GREEN if (0.65 <= abs(xv) <= 2.15) else RED
            return para(f"x = {xv:+.2f}  ({zone})\nAleatoric σ = {ALEA:.2f} (cố định)  |  Epistemic σ = {ep:.2f}", 23, col, y=-3.2)
        rd = always_redraw(rd_box)
        self.add(probe, rd)
        self.play(x_tr.animate.set_value(0.0), run_time=2.5, rate_func=smooth)
        self.wait(0.8)
        self.play(x_tr.animate.set_value(1.5), run_time=2.0, rate_func=smooth)
        self.play(x_tr.animate.set_value(2.9), run_time=2.0, rate_func=smooth)
        end_vo("s2", t0)

        t0 = start_vo("s3")
        box = RoundedRectangle(width=7.8, height=1.6, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -5.2, 0])
        form = para("Var(y*) = E[σ²] (Aleatoric) + Var(μ) (Epistemic)\nMC Dropout & Deep Ensembles giúp AI biết nói 'Tôi không chắc!'", 22, GOLD, y=-5.2)
        self.play(FadeIn(box), FadeIn(form), run_time=0.9)
        end_vo("s3", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
