import json, os
import numpy as np
from common import *

XS = np.linspace(0, 6, 100)
F_TRUE = lambda x: np.sin(1.2 * x) + 0.4 * np.cos(2.5 * x)

def gp_bo(x_ev, y_ev):
    def K(a, b): return np.exp(-0.5 * (a[:, None] - b[None, :])**2 / (0.85**2))
    Koo = K(x_ev, x_ev) + 1e-4 * np.eye(len(x_ev))
    Kso = K(XS, x_ev); Kss = K(XS, XS) + 1e-6 * np.eye(len(XS))
    mu = Kso @ np.linalg.solve(Koo, y_ev)
    sd = np.sqrt(np.maximum(np.diag(Kss - Kso @ np.linalg.solve(Koo, Kso.T)), 0))
    return mu, sd, mu + 2.0 * sd

class BayesianOptUcb(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=1.5):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 0.8) if sid in vo_durs else fb
            self.wait(max(0.4, rem))

        c = cap("Tối ưu hóa Bayes (Bayesian Optimization)", 34, GOLD)
        ax1 = Axes(x_range=[0, 6, 1], y_range=[-2.2, 2.2, 1], x_length=7.4, y_length=3.4,
                   axis_config={"color": DIM, "include_tip": False}).move_to([0, 2.2, 0])
        ax2 = Axes(x_range=[0, 6, 1], y_range=[-1.5, 3.2, 1], x_length=7.4, y_length=2.2,
                   axis_config={"color": DIM, "include_tip": False}).move_to([0, -1.6, 0])
        true_line = DashedVMobject(ax1.plot(F_TRUE, x_range=[0.05, 5.95], color=DIM, stroke_width=2.5), num_dashes=32)
        self.add(c)

        x_ev = [0.6, 3.8]
        y_ev = [F_TRUE(x) for x in x_ev]

        def build_gp_and_ucb(xv, yv):
            mu, sd, ucb = gp_bo(np.array(xv), np.array(yv))
            up = [ax1.c2p(XS[i], np.clip(mu[i]+2*sd[i], -2.1, 2.1)) for i in range(len(XS))]
            dn = [ax1.c2p(XS[i], np.clip(mu[i]-2*sd[i], -2.1, 2.1)) for i in reversed(range(len(XS)))]
            band = Polygon(*(up+dn), fill_color=BLUE, fill_opacity=0.25, stroke_width=0)
            mean_l = VMobject(color=BLUE, stroke_width=3.5).set_points_as_corners([ax1.c2p(XS[i], np.clip(mu[i], -2.1, 2.1)) for i in range(len(XS))])
            ucb_l = VMobject(color=GREEN, stroke_width=3.5).set_points_as_corners([ax2.c2p(XS[i], np.clip(ucb[i], -1.4, 3.1)) for i in range(len(XS))])
            nxt = float(XS[int(np.argmax(ucb))])
            return VGroup(band, mean_l), ucb_l, nxt

        t0 = start_vo("s1")
        gp_g, ucb_l, nxt = build_gp_and_ucb(x_ev, y_ev)
        dots = VGroup(*[Dot(ax1.c2p(x, y), radius=0.10, color=RED) for x, y in zip(x_ev, y_ev)])
        st = para("Khởi đầu 2 điểm thử đỏ → GP ước lượng + UCB chọn điểm tiếp", 23, WHITE, y=-3.7)
        self.play(Create(ax1), Create(ax2), Create(true_line), FadeIn(gp_g), Create(ucb_l), FadeIn(dots), FadeIn(st), run_time=1.6)

        for step in range(1, 5):
            vline = DashedLine(ax1.c2p(nxt, -2.0), ax2.c2p(nxt, -1.4), color=GOLD, stroke_width=3)
            new_y = F_TRUE(nxt)
            new_dot = Dot(ax1.c2p(nxt, new_y), radius=0.11, color=RED)
            x_ev.append(nxt); y_ev.append(new_y)
            new_gp, new_ucb, nxt_new = build_gp_and_ucb(x_ev, y_ev)
            new_st = para(f"Bước {step}: UCB cực đại tại x* = {nxt:.2f} → f(x*) = {new_y:+.2f}", 24, GREEN, y=-3.7)
            self.play(Create(vline), ReplacementTransform(st, new_st), run_time=0.7)
            st = new_st
            self.play(FadeIn(new_dot, scale=1.6), Transform(gp_g, new_gp), Transform(ucb_l, new_ucb), FadeOut(vline), run_time=0.9)
            dots.add(new_dot); nxt = nxt_new
        end_vo("s1", t0)

        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Chỉ 6 lần thử đã khóa chặt cực đại toàn cục!", 32, GREEN))
        best_i = int(np.argmax(y_ev))
        ring = Circle(radius=0.28, color=GOLD, stroke_width=4).move_to(ax1.c2p(x_ev[best_i], y_ev[best_i]))
        self.play(Create(ring), run_time=1.0)
        end_vo("s2", t0)

        t0 = start_vo("s3")
        box = RoundedRectangle(width=7.8, height=1.6, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -5.3, 0])
        form = para("UCB(x) = μ(x) + κ·σ(x)   →   x_next = argmax UCB(x)\nCực kỳ tiết kiệm số lần thử cho bài toán hộp đen tốn kém!", 22, GOLD, y=-5.3)
        self.play(FadeIn(box), FadeIn(form), run_time=0.9)
        end_vo("s3", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
