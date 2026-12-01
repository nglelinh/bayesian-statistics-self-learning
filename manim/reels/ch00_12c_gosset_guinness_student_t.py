import json, math, os
import numpy as np
from common import *


def t_pdf(x, df):
    c = math.exp(math.lgamma((df + 1.0) / 2.0) - math.lgamma(df / 2.0)) / math.sqrt(df * math.pi)
    return c * ((1.0 + (x * x) / df) ** (-(df + 1.0) / 2.0))


class GossetGuinnessStudentT(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 00 · BÀI 0.12 (VÍ DỤ KINH ĐIỂN)",
            "Nhà máy Bia Guinness (1908):\nVì sao Mẫu nhỏ sinh ra Đuôi dày?",
            "Câu chuyện William Gosset ('Student') & Phân phối t",
            hold=2.0,
        )

        # =====================================================================
        # SCENE 1: Guinness Brewery small-batch simulation (n = 4!)
        # =====================================================================
        mark("s1")
        c = cap("Guinness 1908: Mỗi mẻ lúa mạch chỉ có n = 4 mẫu thử!", 25, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        story = para("William Gosset kiểm định giống lúa mạch tại nhà máy bia Guinness (Dublin).\nVì bí mật kinh doanh, ông phải ký bút danh 'Student' khi công bố phân phối t (1908)!", 19, WHITE, y=4.55, w=7.6)
        self.play(FadeIn(story), run_time=1.0)

        # Live sampling of n=4 observations from N(0, 1): compute t = mean / (s / sqrt(4))
        tl = NumberLine(x_range=[-4, 4, 1], length=7.4, color=DIM, include_numbers=False).move_to([0, 2.8, 0])
        tl_l = VGroup(*[Text(str(x), font=FONT, font_size=15, color=DIM).next_to(tl.n2p(x), DOWN, buff=0.12) for x in range(-4, 5, 2)])
        ax = Axes(x_range=[-5, 5, 1], y_range=[0, 0.45, 0.1], x_length=7.6, y_length=4.2,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, -1.25, 0])
        ax_l = VGroup(*[Text(str(x), font=FONT, font_size=16, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.12) for x in range(-4, 5, 2)])

        # 20 histogram bins on [-5, 5] (width 0.5)
        n_bins = 20
        counts = [0] * n_bins
        bars = VGroup(*[
            Rectangle(width=0.33, height=0.02, color=RED, fill_color=RED, fill_opacity=0.72, stroke_width=1)
            .move_to(ax.c2p(-4.75 + i * 0.5, 0) + UP * 0.01) for i in range(n_bins)
        ])
        stat_t = para("Đang thử nghiệm: 0 / 200 mẻ bia (n = 4 → bậc tự do df = 3)", 20, GOLD, y=-4.15, w=7.6)

        self.play(Create(tl), FadeIn(tl_l), Create(ax), FadeIn(ax_l), FadeIn(bars), FadeIn(stat_t), run_time=1.2)

        rng = np.random.default_rng(1908)
        # First 5 batches shown individually so viewers see tiny sample s creating huge |t|!
        for b in range(5):
            samp = rng.normal(0, 1, size=4)
            m_val = float(np.mean(samp))
            s_val = float(np.std(samp, ddof=1))
            t_val = m_val / (s_val / 2.0)
            dots = VGroup(*[Dot(tl.n2p(max(-3.9, min(3.9, v))), radius=0.11, color=GOLD) for v in samp])
            clamped_t = max(-4.95, min(4.95, t_val))
            bi = min(n_bins - 1, max(0, int((clamped_t + 5.0) / 0.5)))
            counts[bi] += 1
            t_dot = Dot(ax.c2p(clamped_t, 0.42), radius=0.11, color=RED)
            self.play(FadeIn(dots, scale=1.4), run_time=0.4)
            self.play(
                t_dot.animate.move_to(ax.c2p(clamped_t, 0.05)),
                Transform(stat_t, para(f"Mẻ #{b+1}: s = {s_val:.2f} → t = {t_val:+.2f}  (s nhỏ bất ngờ làm |t| vọt ra đuôi!)", 19, GOLD, y=-4.15, w=7.6)),
                run_time=0.55,
            )
            self.remove(dots, t_dot)

        # Next 195 batches in 8 fast waves
        for w in range(8):
            for _ in range(25):
                samp = rng.normal(0, 1, size=4)
                t_val = float(np.mean(samp)) / (float(np.std(samp, ddof=1)) / 2.0)
                if -5.0 <= t_val < 5.0:
                    counts[int((t_val + 5.0) / 0.5)] += 1
            tot = 5 + (w + 1) * 25
            anims = [Transform(stat_t, para(f"Đã mô phỏng {tot} mẻ bia (n = 4, df = 3): nhiều giá trị văng ra ngoài ±3!", 20, GOLD, y=-4.15, w=7.6))]
            for i in range(n_bins):
                dens = (counts[i] / tot) / 0.5
                nh = max(0.02, min(4.1, dens * (4.2 / 0.45)))
                nr = Rectangle(width=0.33, height=nh, color=RED, fill_color=RED, fill_opacity=0.72, stroke_width=1).move_to(ax.c2p(-4.75 + i * 0.5, 0) + UP * (nh / 2))
                anims.append(Transform(bars[i], nr))
            self.play(*anims, run_time=0.45)

        # Overlay Normal (dashed blue) vs Student-t(df=3) (solid gold)
        norm_c = ax.plot(lambda x: math.exp(-0.5 * x * x) / math.sqrt(2 * math.pi), x_range=[-4.9, 4.9], color=BLUE, stroke_width=3.5)
        t3_c = ax.plot(lambda x: t_pdf(x, 3.0), x_range=[-4.9, 4.9], color=GOLD, stroke_width=4.5)
        diff_t = para("Xanh = Normal(0,1) đỉnh cao, đuôi tụt nhanh | Vàng = Student-t(df=3) ĐUÔI DÀY HƠN RÕ RỆT!", 19, GOLD, y=-5.25, w=7.6)
        self.play(Create(norm_c), Create(t3_c), FadeIn(diff_t), run_time=1.8)
        self.wait(2.2)

        # =====================================================================
        # SCENE 2: Smooth ValueTracker sweep of df: 1.5 -> 3 -> 10 -> 30!
        # =====================================================================
        mark("s2")
        wipe(self, keep=[c], rt=0.5)
        c = swap_cap(self, c, cap("Tăng cỡ mẫu (df = 1.5 → 3 → 30): Student-t biến thành Normal!", 24, BLUE))

        df_tr = ValueTracker(1.5)
        ax2 = Axes(x_range=[-5, 5, 1], y_range=[0, 0.45, 0.1], x_length=7.6, y_length=5.4,
                   axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.8, 0])
        x2_l = VGroup(*[Text(str(x), font=FONT, font_size=16, color=DIM).next_to(ax2.c2p(x, 0), DOWN, buff=0.14) for x in range(-4, 5, 2)])
        ref_norm = ax2.plot(lambda x: math.exp(-0.5 * x * x) / math.sqrt(2 * math.pi), x_range=[-4.9, 4.9], color=DIM, stroke_width=3)

        def dyn_t():
            df = df_tr.get_value()
            xs = np.linspace(-4.9, 4.9, 140)
            pts = [ax2.c2p(x, t_pdf(x, df)) for x in xs]
            col = RED if df < 4 else (GOLD if df < 12 else GREEN)
            curve = VMobject(color=col, stroke_width=4.5).set_points_smoothly(pts)
            fill = Polygon(ax2.c2p(xs[0], 0), *pts, ax2.c2p(xs[-1], 0), color=col, fill_color=col, fill_opacity=0.26, stroke_width=0)
            return VGroup(fill, curve)

        def dyn_df_txt():
            df = df_tr.get_value()
            st_msg = "Đuôi RẤT DÀY — chống ngoại lai cực tốt!" if df < 4 else ("Đuôi bắt đầu thu gọn dần" if df < 14 else "Gần như trùng khít đường Normal xám!")
            return para(f"Bậc tự do df = {df:.1f}  (cỡ mẫu n ≈ {int(df)+1})\n{st_msg}", 21, GOLD, y=-3.2, w=7.6)

        live_t = always_redraw(dyn_t)
        live_dt = always_redraw(dyn_df_txt)

        self.play(Create(ax2), FadeIn(x2_l), Create(ref_norm), FadeIn(live_t), FadeIn(live_dt), run_time=1.0)
        self.wait(1.0)
        self.play(df_tr.animate.set_value(5.0), run_time=3.0, rate_func=smooth)
        self.wait(1.0)
        self.play(df_tr.animate.set_value(30.0), run_time=4.0, rate_func=smooth)
        self.wait(1.2)
        self.play(df_tr.animate.set_value(2.5), run_time=2.5, rate_func=smooth)

        box = RoundedRectangle(width=7.8, height=1.35, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.2, 0])
        form = para("Student-t: Xuất hiện khi mẫu nhỏ chưa biết σ — và trong Bayes,\ndùng làm Likelihood đuôi dày để mô hình KHÔNG bị điểm ngoại lai kéo lệch!", 19, GOLD, y=-5.2, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
