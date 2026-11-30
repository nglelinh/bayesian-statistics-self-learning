import json, os
import numpy as np
from scipy import stats
from common import *

# Precompute deterministic MH steps on Beta(7, 4)
A, B = 7, 4
rng = np.random.default_rng(11)
STEPS = []
cur = 0.25
for _ in range(28):
    prop = float(np.clip(cur + rng.normal(0, 0.22), 0.03, 0.97))
    p_cur = float(stats.beta.pdf(cur, A, B))
    p_prop = float(stats.beta.pdf(prop, A, B))
    ratio = p_prop / p_cur
    acc = rng.random() < min(1.0, ratio)
    STEPS.append((cur, prop, ratio, acc))
    if acc:
        cur = prop

class MetropolisWalk(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=1.5):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 0.8) if sid in vo_durs else fb
            self.wait(max(0.4, rem))

        c = cap("Metropolis–Hastings: Bước đi ngẫu nhiên", 34, GOLD)
        axes = Axes(x_range=[0, 1, 0.2], y_range=[0, 3.2, 1], x_length=7.4, y_length=4.5,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.3, 0])
        curve = axes.plot(lambda t: stats.beta.pdf(t, A, B), x_range=[0.01, 0.99], color=BLUE, stroke_width=4)
        self.add(c)

        t0 = start_vo("s1")
        self.play(Create(axes), Create(curve), run_time=1.3)
        walker = Dot(axes.c2p(STEPS[0][0], stats.beta.pdf(STEPS[0][0], A, B)), radius=0.14, color=GOLD)
        self.play(FadeIn(walker), run_time=0.5)
        status = para("Khởi đầu tại θ = 0.25 — đề xuất bước nhảy mới", 25, WHITE, y=-2.3)
        self.play(FadeIn(status), run_time=0.5)

        # Animate first 4 steps slowly so viewer sees accept/reject clearly
        hist_dots = VGroup()
        for idx, (s_cur, s_prop, r, acc) in enumerate(STEPS[:4]):
            p1 = axes.c2p(s_cur, stats.beta.pdf(s_cur, A, B))
            p2 = axes.c2p(s_prop, stats.beta.pdf(s_prop, A, B))
            arr = Arrow(p1, p2, buff=0.12, color=GREEN if acc else RED, stroke_width=4)
            col = GREEN if acc else RED
            verdict = "CHẤP NHẬN ✓" if acc else "TỪ CHỐI ✗"
            new_st = para(f"Bước {idx+1}: {s_cur:.2f} → {s_prop:.2f}  |  r = {r:.2f}  →  {verdict}", 24, col, y=-2.3)
            self.play(Create(arr), ReplacementTransform(status, new_st), run_time=0.8)
            status = new_st
            if acc:
                self.play(walker.animate.move_to(p2), run_time=0.7)
            else:
                self.play(Indicate(walker, color=RED), run_time=0.5)
            d_pt = Dot(axes.c2p(s_prop if acc else s_cur, -0.35 - 0.14*(idx%3)), radius=0.07, color=GOLD)
            hist_dots.add(d_pt)
            self.play(FadeOut(arr), FadeIn(d_pt), run_time=0.35)
        end_vo("s1", t0)

        # S2: Fast-forward 24 more steps building the sample cloud
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Chạy tiếp: mẫu tự tụ về đỉnh hậu nghiệm", 33, GREEN))
        for idx, (s_cur, s_prop, r, acc) in enumerate(STEPS[4:], start=5):
            nxt = s_prop if acc else s_cur
            p2 = axes.c2p(nxt, stats.beta.pdf(nxt, A, B))
            d_pt = Dot(axes.c2p(nxt, -0.35 - 0.14*(idx%5)), radius=0.065, color=GREEN if acc else DIM)
            hist_dots.add(d_pt)
            self.play(walker.animate.move_to(p2), FadeIn(d_pt), run_time=0.18)
        end_vo("s2", t0)

        # S3: Closing formula
        t0 = start_vo("s3")
        box = RoundedRectangle(width=7.8, height=1.7, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -5.0, 0])
        form = para("α = min(1, p̃(θ*) / p̃(θ)) — triệt tiêu hoàn toàn mẫu số p(y)!\nKhông cần tính tích phân chuẩn hóa.", 24, GOLD, y=-5.0)
        self.play(FadeIn(box), FadeIn(form), run_time=0.9)
        end_vo("s3", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
