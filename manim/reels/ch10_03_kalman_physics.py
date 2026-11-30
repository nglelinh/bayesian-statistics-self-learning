import json, os
import numpy as np
from common import *

# Realistic 1D physics + Kalman Filter simulation
rng = np.random.default_rng(103)
T = 22
Q, R, V_DT = 0.20, 2.2, 0.85
TRUE_X = np.zeros(T); MEAS_Y = np.zeros(T); EST_M = np.zeros(T); EST_P = np.zeros(T); K_GAIN = np.zeros(T)
m, p = 0.0, 3.5
for t in range(T):
    if t > 0:
        TRUE_X[t] = TRUE_X[t-1] + V_DT + rng.normal(0, np.sqrt(Q))
    MEAS_Y[t] = TRUE_X[t] + rng.normal(0, np.sqrt(R))
    mp = m + V_DT; pp = p + Q
    K = pp / (pp + R)
    m = mp + K * (MEAS_Y[t] - mp)
    p = (1 - K) * pp
    EST_M[t] = m; EST_P[t] = p; K_GAIN[t] = K

class KalmanPhysics(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=1.5):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 0.8) if sid in vo_durs else fb
            self.wait(max(0.4, rem))

        c = cap("Bộ lọc Kalman: Cập nhật Bayes thời gian thực", 33, GOLD)
        axes = Axes(x_range=[0, T-1, 5], y_range=[-3, 22, 5], x_length=7.4, y_length=5.0,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.7, 0])
        self.add(c)

        t0 = start_vo("s1")
        self.play(Create(axes), run_time=1.0)
        # Moving true vehicle dot & Kalman posterior dot with uncertainty vertical bar
        true_dot = Dot(axes.c2p(0, TRUE_X[0]), radius=0.11, color=WHITE)
        kal_dot = Dot(axes.c2p(0, EST_M[0]), radius=0.12, color=BLUE)
        tr_true = TracedPath(true_dot.get_center, stroke_color=WHITE, stroke_width=3, stroke_opacity=0.8)
        tr_kal = TracedPath(kal_dot.get_center, stroke_color=BLUE, stroke_width=4)
        self.add(tr_true, tr_kal, true_dot, kal_dot)
        rd = para("Trắng: vật thật  |  Đỏ: radar nhiễu  |  Xanh: Kalman", 23, WHITE, y=-3.2)
        self.play(FadeIn(rd), run_time=0.5)

        for step in range(1, 9):
            meas_dot = Dot(axes.c2p(step, MEAS_Y[step]), radius=0.08, color=RED)
            sd = np.sqrt(EST_P[step])
            err_bar = Line(axes.c2p(step, EST_M[step] - 2*sd), axes.c2p(step, EST_M[step] + 2*sd), color=BLUE, stroke_width=4, stroke_opacity=0.6)
            new_rd = para(f"t = {step:2d}  |  Đo y = {MEAS_Y[step]:5.2f}  |  Kalman Gain K = {K_GAIN[step]:.2f}\nƯớc lượng m = {EST_M[step]:5.2f}  ±  2σ = {2*sd:.2f}", 23, GOLD, y=-3.2)
            self.play(
                true_dot.animate.move_to(axes.c2p(step, TRUE_X[step])),
                FadeIn(meas_dot, scale=1.5),
                kal_dot.animate.move_to(axes.c2p(step, EST_M[step])),
                Create(err_bar),
                ReplacementTransform(rd, new_rd),
                run_time=0.65,
            )
            rd = new_rd
        end_vo("s1", t0)

        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Độ bất định hội tụ & bám sát quỹ đạo thực", 32, GREEN))
        for step in range(9, T):
            meas_dot = Dot(axes.c2p(step, MEAS_Y[step]), radius=0.075, color=RED)
            sd = np.sqrt(EST_P[step])
            err_bar = Line(axes.c2p(step, EST_M[step] - 2*sd), axes.c2p(step, EST_M[step] + 2*sd), color=BLUE, stroke_width=3.5, stroke_opacity=0.55)
            new_rd = para(f"t = {step:2d}  |  K = {K_GAIN[step]:.2f}  |  m = {EST_M[step]:5.2f}  ±  2σ = {2*sd:.2f}", 23, GREEN, y=-3.2)
            self.play(
                true_dot.animate.move_to(axes.c2p(step, TRUE_X[step])),
                FadeIn(meas_dot),
                kal_dot.animate.move_to(axes.c2p(step, EST_M[step])),
                Create(err_bar),
                ReplacementTransform(rd, new_rd),
                run_time=0.32,
            )
            rd = new_rd
        end_vo("s2", t0)

        t0 = start_vo("s3")
        box = RoundedRectangle(width=7.8, height=1.7, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -5.2, 0])
        form = para("Dự đoán: P⁻ = P + Q   |   Cập nhật: K = P⁻ / (P⁻ + R)\nBộ lọc Kalman chính là cập nhật Bayes Chuẩn–Chuẩn tuần tự!", 23, GOLD, y=-5.2)
        self.play(FadeIn(box), FadeIn(form), run_time=0.9)
        end_vo("s3", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
