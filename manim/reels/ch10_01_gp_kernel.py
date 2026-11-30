import json, os
import numpy as np
from common import *

XS = np.linspace(0, 10, 90)
X_OBS = np.array([1.2, 3.0, 5.1, 7.4, 8.8])
Y_OBS = np.array([0.95, 0.12, -0.92, 0.88, 0.55])

def gp_post(x_ev, y_ev, ell=1.2, noise=0.15):
    def K(a, b):
        return np.exp(-0.5 * (a[:, None] - b[None, :])**2 / (ell**2))
    if len(x_ev) == 0:
        return np.zeros_like(XS), np.ones_like(XS)
    Koo = K(x_ev, x_ev) + (noise**2 + 1e-5) * np.eye(len(x_ev))
    Kso = K(XS, x_ev)
    Kss = K(XS, XS) + 1e-6 * np.eye(len(XS))
    mu = Kso @ np.linalg.solve(Koo, y_ev)
    cov = Kss - Kso @ np.linalg.solve(Koo, Kso.T)
    return mu, np.sqrt(np.maximum(np.diag(cov), 0))

class GpKernelPosterior(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=1.5):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 0.8) if sid in vo_durs else fb
            self.wait(max(0.4, rem))

        c = cap("Quá trình Gaussian (GP) & Hàm nhân", 34, GOLD)
        axes = Axes(x_range=[0, 10, 2], y_range=[-2.6, 2.6, 1], x_length=7.4, y_length=5.0,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.7, 0])
        self.add(c)

        def make_band_and_mean(mu, sd):
            pts_up = [axes.c2p(XS[i], np.clip(mu[i] + 2*sd[i], -2.5, 2.5)) for i in range(len(XS))]
            pts_dn = [axes.c2p(XS[i], np.clip(mu[i] - 2*sd[i], -2.5, 2.5)) for i in reversed(range(len(XS)))]
            poly = Polygon(*(pts_up + pts_dn), fill_color=BLUE, fill_opacity=0.28, stroke_width=0)
            line = VMobject(color=BLUE, stroke_width=4).set_points_as_corners([axes.c2p(XS[i], np.clip(mu[i], -2.5, 2.5)) for i in range(len(XS))])
            return VGroup(poly, line)

        # S1: Add data points one by one -> watch uncertainty pinch!
        t0 = start_vo("s1")
        mu0, sd0 = gp_post(np.array([]), np.array([]))
        gp_mob = make_band_and_mean(mu0, sd0)
        st = para("Prior GP: chưa có dữ liệu → bất định đều khắp miền", 24, WHITE, y=-3.2)
        self.play(Create(axes), FadeIn(gp_mob), FadeIn(st), run_time=1.3)
        dots = VGroup()
        for k in range(1, 6):
            dot = Dot(axes.c2p(X_OBS[k-1], Y_OBS[k-1]), radius=0.11, color=RED)
            dots.add(dot)
            muk, sdk = gp_post(X_OBS[:k], Y_OBS[:k], ell=1.2)
            new_gp = make_band_and_mean(muk, sdk)
            new_st = para(f"Thêm điểm #{k} ({X_OBS[k-1]:.1f}, {Y_OBS[k-1]:+.2f}) → dải bất định thắt chặt ngay tại đó!", 23, GOLD, y=-3.2)
            self.play(FadeIn(dot, scale=1.6), Transform(gp_mob, new_gp), ReplacementTransform(st, new_st), run_time=0.9)
            st = new_st
        end_vo("s1", t0)

        # S2: Sweep length-scale ell live
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Đổi length-scale ℓ: mượt hay gồ ghề?", 33, BLUE))
        ell_tr = ValueTracker(1.2)
        self.remove(gp_mob, st)
        gp_dyn = always_redraw(lambda: make_band_and_mean(*gp_post(X_OBS, Y_OBS, ell=ell_tr.get_value())))
        rd_ell = always_redraw(lambda: para(f"Kernel RBF với ℓ = {ell_tr.get_value():.2f}  (ℓ nhỏ = gắt, ℓ lớn = mượt)", 24, BLUE, y=-3.2))
        self.add(gp_dyn, dots, rd_ell)
        self.play(ell_tr.animate.set_value(0.45), run_time=2.4, rate_func=smooth)
        self.play(ell_tr.animate.set_value(2.6), run_time=2.8, rate_func=smooth)
        end_vo("s2", t0)

        t0 = start_vo("s3")
        box = RoundedRectangle(width=7.8, height=1.7, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -5.2, 0])
        form = para("k(x, x') = σ_f² · exp(−(x − x')² / 2ℓ²)\nBất định tự co sát dữ liệu và phình rộng ở vùng trống!", 23, GOLD, y=-5.2)
        self.play(FadeIn(box), FadeIn(form), run_time=0.9)
        end_vo("s3", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
