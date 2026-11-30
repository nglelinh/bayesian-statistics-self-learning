import json, os
import numpy as np
from common import *

# Real Hamiltonian Leapfrog simulation in 1D potential bowl U(q) = 0.5*q^2 + 0.08*q^4
def grad_U(q):
    return q + 0.32 * (q ** 3)
def U_fn(q):
    return 0.5 * q**2 + 0.08 * q**4

def leapfrog_traj(q0, p0, eps=0.08, n_steps=90):
    qs, ps = [q0], [p0]
    q, p = q0, p0
    for _ in range(n_steps):
        p = p - 0.5 * eps * grad_U(q)
        q = q + eps * p
        p = p - 0.5 * eps * grad_U(q)
        qs.append(q); ps.append(p)
    return np.array(qs), np.array(ps)

QS, PS = leapfrog_traj(-2.1, 1.35, eps=0.06, n_steps=110)
H0 = U_fn(QS[0]) + 0.5 * PS[0]**2
H_END = U_fn(QS[-1]) + 0.5 * PS[-1]**2
assert abs(H_END - H0) < 0.02

class HmcPhysics(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=1.5):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 0.8) if sid in vo_durs else fb
            self.wait(max(0.4, rem))

        c = cap("HMC: Viên bi trượt trong giếng thế năng", 34, GOLD)
        axes = Axes(x_range=[-3, 3, 1], y_range=[0, 5.5, 1], x_length=7.4, y_length=5.0,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        bowl = axes.plot(lambda q: U_fn(q), x_range=[-2.45, 2.45], color=BLUE, stroke_width=4.5)
        lbl = para("Thế năng U(θ) = −log p(θ | y)", 25, BLUE, y=4.3)
        self.add(c)

        t0 = start_vo("s1")
        self.play(Create(axes), Create(bowl), FadeIn(lbl), run_time=1.4)

        idx_tr = ValueTracker(0.0)
        ball = always_redraw(lambda: Dot(
            axes.c2p(QS[int(idx_tr.get_value())], U_fn(QS[int(idx_tr.get_value())])),
            radius=0.16, color=GOLD
        ))
        path = TracedPath(lambda: axes.c2p(QS[int(idx_tr.get_value())], U_fn(QS[int(idx_tr.get_value())])),
                          stroke_color=GOLD, stroke_width=4, stroke_opacity=0.75)
        def energy_readout():
            i = int(idx_tr.get_value())
            u_v = U_fn(QS[i]); k_v = 0.5 * PS[i]**2; h_v = u_v + k_v
            return para(f"Vị trí θ = {QS[i]:+.2f}   |   Động lượng p = {PS[i]:+.2f}\nU = {u_v:.2f}  +  K = {k_v:.2f}  =  H = {h_v:.2f} (bảo toàn!)", 24, WHITE, y=-3.2)
        rd = always_redraw(energy_readout)
        self.add(path, ball, rd)
        self.play(idx_tr.animate.set_value(len(QS) - 1), run_time=6.0, rate_func=linear)
        end_vo("s1", t0)

        # S2: Second kick with different random momentum -> slides smoothly to other side
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Đổi động lượng ngẫu nhiên → khám phá xa", 33, GREEN))
        QS2, PS2 = leapfrog_traj(float(QS[-1]), -1.9, eps=0.06, n_steps=95)
        idx2 = ValueTracker(0.0)
        self.remove(ball, rd, path)
        ball2 = always_redraw(lambda: Dot(
            axes.c2p(QS2[int(idx2.get_value())], U_fn(QS2[int(idx2.get_value())])),
            radius=0.16, color=GREEN
        ))
        path2 = TracedPath(lambda: axes.c2p(QS2[int(idx2.get_value())], U_fn(QS2[int(idx2.get_value())])),
                           stroke_color=GREEN, stroke_width=4, stroke_opacity=0.8)
        rd2 = always_redraw(lambda: para(
            f"Quỹ đạo NUTS mới: θ = {QS2[int(idx2.get_value())]:+.2f}  |  p = {PS2[int(idx2.get_value())]:+.2f}\nTích phân Leapfrog giữ H ≈ {U_fn(QS2[int(idx2.get_value())])+0.5*PS2[int(idx2.get_value())]**2:.2f}",
            24, GREEN, y=-3.2
        ))
        self.add(path2, ball2, rd2)
        self.play(idx2.animate.set_value(len(QS2) - 1), run_time=5.0, rate_func=linear)
        end_vo("s2", t0)

        t0 = start_vo("s3")
        box = RoundedRectangle(width=7.8, height=1.7, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -5.2, 0])
        form = para("H(θ, p) = U(θ) + ½p²   →   dθ/dt = p,  dp/dt = −∇U(θ)\nKiểm tra hội tụ: R̂ < 1.01, ESS > 400, 0 divergences.", 23, GOLD, y=-5.2)
        self.play(FadeIn(box), FadeIn(form), run_time=0.9)
        end_vo("s3", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
