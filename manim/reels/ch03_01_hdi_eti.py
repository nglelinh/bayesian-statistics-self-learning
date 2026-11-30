import json, os
import numpy as np
from scipy import stats
from common import *

# Math block: Beta(2, 10)
A, B = 2, 10
xs = np.linspace(0.0, 0.7, 300)
ys = stats.beta.pdf(xs, A, B)
ETI_LO, ETI_HI = stats.beta.ppf([0.025, 0.975], A, B)
grid = np.linspace(0, 1, 5000)
pdf_g = stats.beta.pdf(grid, A, B)
order = np.argsort(pdf_g)[::-1]
cs = np.cumsum(pdf_g[order]) / np.sum(pdf_g)
hdi_pts = grid[order[cs <= 0.95]]
HDI_LO, HDI_HI = float(hdi_pts.min()), float(hdi_pts.max())
HDI_LEVEL = float(stats.beta.pdf(HDI_HI, A, B))
assert ETI_HI - ETI_LO > HDI_HI - HDI_LO

class SamplingHdiEti(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=1.5):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 0.8) if sid in vo_durs else fb
            self.wait(max(0.4, rem))

        c = cap("Lấy mẫu hậu nghiệm: HDI vs ETI", 36, GOLD)
        axes = Axes(x_range=[0, 0.7, 0.1], y_range=[0, 4.5, 1], x_length=7.4, y_length=5.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.7, 0])
        curve = axes.plot(lambda t: stats.beta.pdf(t, A, B), x_range=[0.002, 0.69], color=BLUE, stroke_width=4)
        lbl_curve = para("Hậu nghiệm Beta(2, 10) — lệch phải mạnh", 26, BLUE, y=4.3)
        self.add(c)

        # S1: Draw curve & rain sample dots into live count
        t0 = start_vo("s1")
        self.play(Create(axes), Create(curve), FadeIn(lbl_curve), run_time=1.4)
        rng = np.random.default_rng(7)
        draws = rng.beta(A, B, size=45)
        dots = VGroup()
        cnt_tracker = ValueTracker(0)
        cnt_lbl = always_redraw(lambda: para(
            f"Số mẫu đã rút: {int(cnt_tracker.get_value())}  |  P(θ < 0.20) ≈ 68%", 24, WHITE, y=-3.2
        ))
        self.add(cnt_lbl)
        for i, d in enumerate(draws):
            if d > 0.68: continue
            p_top = axes.c2p(d, stats.beta.pdf(d, A, B))
            p_bot = axes.c2p(d, 0.08 + 0.14 * (i % 4))
            dot = Dot(p_top, radius=0.06, color=GOLD if d < 0.20 else WHITE)
            dots.add(dot)
        self.play(LaggedStart(*[FadeIn(d, shift=DOWN*0.5) for d in dots], lag_ratio=0.06),
                  cnt_tracker.animate.set_value(45), run_time=3.5)
        end_vo("s1", t0)

        # S2: ETI 95% cuts 2.5% each tail
        t0 = start_vo("s2")
        self.play(FadeOut(dots), FadeOut(cnt_lbl), run_time=0.4)
        c = swap_cap(self, c, cap("1. Khoảng ETI 95% (cắt đều 2 đuôi)", 34, BLUE))
        eti_area = axes.get_area(curve, x_range=[ETI_LO, ETI_HI], color=BLUE, opacity=0.42)
        eti_bar = Line(axes.c2p(ETI_LO, -0.35), axes.c2p(ETI_HI, -0.35), color=BLUE, stroke_width=8)
        eti_txt = para(f"95% ETI: [{ETI_LO:.3f}, {ETI_HI:.3f}]   (độ rộng = {ETI_HI-ETI_LO:.3f})", 25, BLUE, y=-3.2)
        self.play(FadeIn(eti_area), Create(eti_bar), FadeIn(eti_txt), run_time=1.8)
        end_vo("s2", t0)

        # S3: Animated sliding horizontal density threshold carving out 95% HDI
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("2. Khoảng HDI 95% (hẹp nhất)", 34, GOLD))
        self.play(FadeOut(eti_area), run_time=0.4)
        lvl = ValueTracker(3.8)
        h_line = always_redraw(lambda: DashedLine(
            axes.c2p(0, lvl.get_value()), axes.c2p(0.68, lvl.get_value()), color=RED, stroke_width=3
        ))
        def get_hdi_region():
            h = lvl.get_value()
            above = xs[ys >= h]
            if len(above) < 2:
                return VGroup()
            return axes.get_area(curve, x_range=[max(0.002, float(above[0])), min(0.68, float(above[-1]))], color=GOLD, opacity=0.48)
        hdi_dyn = always_redraw(get_hdi_region)
        lvl_txt = always_redraw(lambda: para(f"Ngưỡng mật độ đang hạ: p = {lvl.get_value():.2f}", 24, RED, y=-4.2))
        self.add(hdi_dyn, h_line, lvl_txt)
        self.play(lvl.animate.set_value(HDI_LEVEL), run_time=4.0, rate_func=smooth)
        hdi_bar = Line(axes.c2p(HDI_LO, -0.75), axes.c2p(HDI_HI, -0.75), color=GOLD, stroke_width=8)
        hdi_txt = para(f"95% HDI: [{HDI_LO:.3f}, {HDI_HI:.3f}]   (độ rộng = {HDI_HI-HDI_LO:.3f})", 25, GOLD, y=-5.1)
        self.play(Create(hdi_bar), FadeIn(hdi_txt), run_time=1.2)
        end_vo("s3", t0)

        # S4: Brief closing takeaway
        t0 = start_vo("s4")
        box = RoundedRectangle(width=7.8, height=1.6, corner_radius=0.2, color=GREEN, fill_color=CELL, fill_opacity=0.9).move_to([0, -5.8, 0])
        take = para("Chốt: Phân phối lệch → HDI hẹp hơn ETI\nvà luôn giữ đúng vùng mật độ cao nhất!", 24, GREEN, y=-5.8)
        self.play(FadeOut(lvl_txt), FadeOut(hdi_txt), FadeIn(box), FadeIn(take), run_time=1.0)
        end_vo("s4", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
