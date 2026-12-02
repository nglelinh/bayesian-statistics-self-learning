import json, math, os
import numpy as np
from common import *


def beta_pdf(x, a, b):
    x = min(0.995, max(0.005, x))
    lb = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    return min(6.0, math.exp((a - 1) * math.log(x) + (b - 1) * math.log(1 - x) - lb))


def gamma_pdf(x, a, b):
    if x <= 0.01:
        return 0.0
    lp = a * math.log(b) - math.lgamma(a) + (a - 1) * math.log(x) - b * x
    return min(1.5, math.exp(lp))


class ConjugateTrioLive(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 02 · BÀI 2.5 (PRIOR LIÊN HỢP)",
            "Phép màu 3 Cặp Liên hợp Kinh điển:\nCập nhật Hậu nghiệm chỉ bằng Phép CỘNG!",
            "Beta–Binomial · Gamma–Poisson · Normal–Normal",
            hold=2.0,
        )

        # Pair 1: Beta-Binomial
        mark("s1")
        c = cap("1. Beta–Binomial (Tỷ lệ θ ∈ [0,1]): Chỉ việc CỘNG số đếm!", 23, BLUE)
        self.play(FadeIn(c), run_time=0.5)

        t_tr = ValueTracker(0.0)
        ax1 = Axes(x_range=[0, 1, 0.2], y_range=[0, 5.5, 1], x_length=7.4, y_length=4.8,
                   axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xs1 = np.linspace(0.01, 0.99, 130)

        def dyn_bb():
            u = t_tr.get_value()
            a, b = 2 + 18 * u, 2 + 7 * u
            pts = [ax1.c2p(x, beta_pdf(x, a, b)) for x in xs1]
            cur = VMobject(color=BLUE, stroke_width=4.5).set_points_smoothly(pts)
            fl = Polygon(ax1.c2p(xs1[0], 0), *pts, ax1.c2p(xs1[-1], 0), color=BLUE, fill_color=BLUE, fill_opacity=0.28, stroke_width=0)
            return VGroup(fl, cur)

        def dyn_bb_t():
            u = t_tr.get_value()
            k, f = int(round(18 * u)), int(round(7 * u))
            return para(f"Prior Beta(2, 2) + Dữ liệu ({k} thành công, {f} thất bại)\n→ Posterior = Beta(2+{k}, 2+{f}) = Beta({2+k}, {2+f})!", 20, BLUE, y=-3.0, w=7.6)

        l1, lt1 = always_redraw(dyn_bb), always_redraw(dyn_bb_t)
        self.play(Create(ax1), FadeIn(l1), FadeIn(lt1), run_time=1.0)
        self.play(t_tr.animate.set_value(1.0), run_time=3.2, rate_func=smooth)
        self.wait(1.2)

        # Pair 2: Gamma-Poisson
        mark("s2")
        wipe(self, keep=[c], rt=0.45)
        c = swap_cap(self, c, cap("2. Gamma–Poisson (Tốc độ λ > 0): Cộng Tổng sự kiện & Thời gian!", 21, GREEN))
        t_tr.set_value(0.0)
        ax2 = Axes(x_range=[0, 7, 1], y_range=[0, 1.15, 0.25], x_length=7.4, y_length=4.8,
                   axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xs2 = np.linspace(0.05, 6.95, 130)

        def dyn_gp():
            u = t_tr.get_value()
            a, b = 2 + 25 * u, 1 + 10 * u
            pts = [ax2.c2p(x, gamma_pdf(x, a, b)) for x in xs2]
            cur = VMobject(color=GREEN, stroke_width=4.5).set_points_smoothly(pts)
            fl = Polygon(ax2.c2p(xs2[0], 0), *pts, ax2.c2p(xs2[-1], 0), color=GREEN, fill_color=GREEN, fill_opacity=0.28, stroke_width=0)
            return VGroup(fl, cur)

        def dyn_gp_t():
            u = t_tr.get_value()
            sx, n = int(round(25 * u)), int(round(10 * u))
            return para(f"Prior Gamma(2, 1) + Dữ liệu ({sx} sự cố trong {n} giờ)\n→ Posterior = Gamma(2+{sx}, 1+{n}) = Gamma({2+sx}, {1+n})!", 20, GREEN, y=-3.0, w=7.6)

        l2, lt2 = always_redraw(dyn_gp), always_redraw(dyn_gp_t)
        self.play(Create(ax2), FadeIn(l2), FadeIn(lt2), run_time=1.0)
        self.play(t_tr.animate.set_value(1.0), run_time=3.2, rate_func=smooth)
        self.wait(1.2)

        # Pair 3: Normal-Normal (Precision weighting!)
        mark("s3")
        wipe(self, keep=[c], rt=0.45)
        c = swap_cap(self, c, cap("3. Normal–Normal (Trung bình μ): Cộng ĐỘ CHÍNH XÁC τ = 1/σ²!", 22, GOLD))
        t_tr.set_value(0.0)
        ax3 = Axes(x_range=[155, 185, 5], y_range=[0, 0.25, 0.05], x_length=7.4, y_length=4.8,
                   axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xs3 = np.linspace(156, 184, 130)

        def dyn_nn():
            u = t_tr.get_value()
            n = 20.0 * u
            tau0 = 1.0 / (8.0**2)
            tau_d = n / (10.0**2)
            tau_p = tau0 + tau_d
            mu_p = (tau0 * 165.0 + tau_d * 172.0) / tau_p
            sd_p = 1.0 / math.sqrt(tau_p)
            pts = [ax3.c2p(x, min(0.24, math.exp(-0.5 * ((x - mu_p) / sd_p) ** 2) / (sd_p * math.sqrt(2 * math.pi)))) for x in xs3]
            cur = VMobject(color=GOLD, stroke_width=4.5).set_points_smoothly(pts)
            fl = Polygon(ax3.c2p(xs3[0], 0), *pts, ax3.c2p(xs3[-1], 0), color=GOLD, fill_color=GOLD, fill_opacity=0.28, stroke_width=0)
            return VGroup(fl, cur)

        def dyn_nn_t():
            u = t_tr.get_value()
            n = int(round(20 * u))
            tau0 = 1.0 / 64.0
            tau_d = n / 100.0
            mu_p = (tau0 * 165.0 + tau_d * 172.0) / (tau0 + tau_d)
            sd_p = 1.0 / math.sqrt(tau0 + tau_d)
            return para(f"Prior N(165, 8²) + {n} mẫu (TB = 172, σ = 10)\n→ Posterior = N({mu_p:.1f}, {sd_p:.1f}²)  |  Độ chính xác τ_post = τ₀ + n/σ²!", 19, GOLD, y=-3.0, w=7.6)

        l3, lt3 = always_redraw(dyn_nn), always_redraw(dyn_nn_t)
        self.play(Create(ax3), FadeIn(l3), FadeIn(lt3), run_time=1.0)
        self.play(t_tr.animate.set_value(1.0), run_time=3.2, rate_func=smooth)
        self.wait(1.8)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
