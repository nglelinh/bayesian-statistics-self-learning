import json, math, os
import numpy as np
from common import *


class PoissonExpLiveWorld(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 00 · BÀI 0.3 (VIDEO 3/3)",
            "Quán Cà phê & Trạm Xe buýt:\nPoisson & Exponential sinh ra từ đâu?",
            "Một dòng sự kiện → Hai phân phối song sinh",
            hold=2.0,
        )

        # =====================================================================
        # SCENE 1: Coffee shop timeline — 1 stream gives BOTH K (Poisson) & T (Exp)
        # =====================================================================
        mark("s1")
        c = cap("Cùng 1 dòng khách: Đếm SỐ LƯỢNG hay đo THỜI GIAN CHỜ?", 25, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        tl = NumberLine(x_range=[0, 60, 10], length=7.4, color=DIM, include_numbers=False).move_to([0, 3.1, 0])
        tl_lbls = VGroup(*[
            Text(f"{m}p", font=FONT, font_size=16, color=DIM).next_to(tl.n2p(m), DOWN, buff=0.14)
            for m in range(0, 61, 10)
        ])
        cursor = Line([tl.n2p(0)[0], 3.55, 0], [tl.n2p(0)[0], 2.65, 0], color=GOLD, stroke_width=4)
        shop_lbl = para("Quán cà phê: trung bình λ = 3 khách / giờ (mỗi khách đến ngẫu nhiên độc lập)", 20, WHITE, y=4.35, w=7.6)

        self.play(Create(tl), FadeIn(tl_lbls), FadeIn(shop_lbl), FadeIn(cursor), run_time=1.0)

        # Sweep cursor across 60 minutes while 4 customers arrive
        arrs = [8.5, 19.0, 41.5, 53.0]
        arr_dots = VGroup()
        gaps = VGroup()
        prev_t = 0.0
        for idx, t_arr in enumerate(arrs):
            self.play(cursor.animate.move_to([tl.n2p(t_arr)[0], 3.1, 0]), run_time=0.95, rate_func=linear)
            d = Dot(tl.n2p(t_arr), radius=0.14, color=BLUE)
            ring = Circle(radius=0.25, color=BLUE, stroke_width=2.5).move_to(d)
            arr_dots.add(d)
            brace = Line(tl.n2p(prev_t) + UP * 0.45, tl.n2p(t_arr) + UP * 0.45, color=GREEN, stroke_width=3.5)
            gap_t = Text(f"Δt={t_arr - prev_t:.1f}p", font=FONT, font_size=15, color=GREEN).next_to(brace, UP, buff=0.06)
            gaps.add(VGroup(brace, gap_t))
            self.play(FadeIn(d, scale=1.5), Create(brace), FadeIn(gap_t), FadeOut(ring, scale=1.8), run_time=0.45)
            prev_t = t_arr
        self.play(cursor.animate.move_to([tl.n2p(60)[0], 3.1, 0]), run_time=0.5, rate_func=linear)

        # Two cards below showing the dual view
        b_poi = RoundedRectangle(width=3.75, height=2.2, corner_radius=0.18, color=BLUE, fill_color=CELL, fill_opacity=0.94).move_to([-2.0, 0.2, 0])
        t_poi = para("POISSON(λ = 3)\nĐếm số chấm xanh\ntrong 1 giờ cố định\n\nGiờ này: K = 4 khách", 19, BLUE, x=-2.0, y=0.2, w=3.35)
        b_exp = RoundedRectangle(width=3.75, height=2.2, corner_radius=0.18, color=GREEN, fill_color=CELL, fill_opacity=0.94).move_to([2.0, 0.2, 0])
        t_exp = para("EXPONENTIAL(λ = 3)\nĐo độ dài đoạn xanh lá\ngiữa 2 khách liên tiếp\n\nΔt = 8.5, 10.5, 22.5...", 19, GREEN, x=2.0, y=0.2, w=3.35)
        self.play(FadeIn(b_poi), FadeIn(t_poi), FadeIn(b_exp), FadeIn(t_exp), run_time=1.3)
        self.wait(1.8)

        # =====================================================================
        # SCENE 2: Live dual simulation (48 hours) birthing BOTH histograms!
        # =====================================================================
        mark("s2")
        wipe(self, keep=[c], rt=0.5)
        c = swap_cap(self, c, cap("Chạy 48 giờ liên tiếp → Hai phân phối cùng lớn lên!", 26, BLUE))

        # Top: mini live timeline strip
        mini_tl = NumberLine(x_range=[0, 1, 0.25], length=7.4, color=DIM, include_numbers=False).move_to([0, 4.4, 0])
        hr_lbl = para("Giờ thứ 0 / 48  (λ = 3 sự kiện/giờ)", 21, GOLD, y=5.15, w=7.2)

        # Middle: Poisson histogram (K = 0..8)
        ax_p = Axes(x_range=[-0.5, 8.5, 1], y_range=[0, 0.32, 0.1], x_length=7.4, y_length=2.8,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.45, 0])
        p_lbl = para("Số sự kiện mỗi giờ K  →  Poisson(λ = 3)", 19, BLUE, y=3.15, w=7.2)
        px_lbls = VGroup(*[Text(str(k), font=FONT, font_size=15, color=DIM).next_to(ax_p.c2p(k, 0), DOWN, buff=0.1) for k in range(9)])
        p_bars = VGroup(*[
            Rectangle(width=0.55, height=0.02, color=BLUE, fill_color=BLUE, fill_opacity=0.75)
            .move_to(ax_p.c2p(k, 0) + UP * 0.01) for k in range(9)
        ])

        # Bottom: Exponential histogram (T in 8 bins [0, 1.6])
        ax_e = Axes(x_range=[0, 1.6, 0.4], y_range=[0, 3.2, 1.0], x_length=7.4, y_length=2.8,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, -3.1, 0])
        e_lbl = para("Khoảng chờ giữa 2 sự kiện T (giờ)  →  Exponential(λ = 3)", 19, GREEN, y=-1.35, w=7.4)
        ex_lbls = VGroup(*[Text(f"{x:.1f}", font=FONT, font_size=15, color=DIM).next_to(ax_e.c2p(x, 0), DOWN, buff=0.1) for x in [0.0, 0.4, 0.8, 1.2, 1.6]])
        e_bars = VGroup(*[
            Rectangle(width=0.78, height=0.02, color=GREEN, fill_color=GREEN, fill_opacity=0.75)
            .move_to(ax_e.c2p(0.1 + i * 0.2, 0) + UP * 0.01) for i in range(8)
        ])

        self.play(
            Create(mini_tl), FadeIn(hr_lbl),
            Create(ax_p), FadeIn(p_lbl), FadeIn(px_lbls), FadeIn(p_bars),
            Create(ax_e), FadeIn(e_lbl), FadeIn(ex_lbls), FadeIn(e_bars),
            run_time=1.3,
        )

        rng = np.random.default_rng(77)
        p_counts = [0] * 9
        e_counts = [0] * 8
        total_gaps = 0

        for step in range(12):  # 12 steps x 4 hours = 48 hours
            step_dots = VGroup()
            for _ in range(4):
                k = min(8, int(rng.poisson(3.0)))
                p_counts[k] += 1
                if k > 0:
                    ts = np.sort(rng.uniform(0.0, 1.0, k))
                    prev = 0.0
                    for t_val in ts:
                        gap = t_val - prev
                        prev = t_val
                        b_idx = min(7, int(gap / 0.2))
                        e_counts[b_idx] += 1
                        total_gaps += 1
                    for t_val in ts:
                        step_dots.add(Dot(mini_tl.n2p(t_val), radius=0.08, color=GOLD))
            hrs_done = (step + 1) * 4
            anims = [FadeIn(step_dots), Transform(hr_lbl, para(f"Giờ thứ {hrs_done} / 48  |  Đã đo {total_gaps} khoảng chờ", 21, GOLD, y=5.15, w=7.2))]
            for k in range(9):
                frac = p_counts[k] / hrs_done
                nh = max(0.02, min(2.75, frac * (2.8 / 0.32)))
                nr = Rectangle(width=0.55, height=nh, color=BLUE, fill_color=BLUE, fill_opacity=0.78).move_to(ax_p.c2p(k, 0) + UP * (nh / 2))
                anims.append(Transform(p_bars[k], nr))
            for i in range(8):
                dens = (e_counts[i] / max(1, total_gaps)) / 0.2
                nh = max(0.02, min(2.75, dens * (2.8 / 3.2)))
                nr = Rectangle(width=0.78, height=nh, color=GREEN, fill_color=GREEN, fill_opacity=0.78).move_to(ax_e.c2p(0.1 + i * 0.2, 0) + UP * (nh / 2))
                anims.append(Transform(e_bars[i], nr))
            self.play(*anims, run_time=0.55)
            self.remove(step_dots)

        # Overlay theoretical curves!
        p_curve = VMobject(color=GOLD, stroke_width=4).set_points_smoothly([
            ax_p.c2p(k, math.exp(-3) * (3**k) / math.factorial(k)) for k in range(9)
        ])
        e_curve = ax_e.plot(lambda x: 3.0 * math.exp(-3.0 * x), x_range=[0.0, 1.58], color=GOLD, stroke_width=4)
        self.play(Create(p_curve), Create(e_curve), run_time=1.8)
        why_exp = para("Exponential luôn CAO NHẤT ở t = 0: muốn chờ lâu, sự kiện phải 'trượt' qua mọi khoảnh khắc trước đó!", 20, GOLD, y=-5.4, w=7.6)
        self.play(FadeIn(why_exp), run_time=1.0)
        self.wait(2.0)

        # =====================================================================
        # SCENE 3: Smooth ValueTracker sweep of λ = 0.8 → 3.0 → 9.0
        # =====================================================================
        mark("s3")
        wipe(self, keep=[c], rt=0.5)
        c = swap_cap(self, c, cap("Kéo tốc độ λ từ 0.8 → 3.0 → 9.0: Hình dạng biến đổi!", 26, GOLD))

        lam_tr = ValueTracker(0.8)
        ax_p2 = Axes(x_range=[-0.5, 16.5, 2], y_range=[0, 0.50, 0.1], x_length=7.6, y_length=3.4,
                     axis_config={"color": DIM, "include_tip": False}).move_to([0, 2.2, 0])
        ax_e2 = Axes(x_range=[0, 2.0, 0.5], y_range=[0, 4.5, 1.0], x_length=7.6, y_length=2.8,
                     axis_config={"color": DIM, "include_tip": False}).move_to([0, -2.2, 0])

        def dyn_poisson():
            lam = lam_tr.get_value()
            g = VGroup()
            for k in range(17):
                pr = math.exp(-lam) * (lam**k) / math.factorial(k)
                h = max(0.02, min(3.35, pr * (3.4 / 0.50)))
                r = Rectangle(width=0.36, height=h, color=BLUE, fill_color=BLUE, fill_opacity=0.78, stroke_width=1)
                r.move_to(ax_p2.c2p(k, 0) + UP * (h / 2))
                g.add(r)
            return g

        def dyn_exp():
            lam = lam_tr.get_value()
            xs = np.linspace(0.0, 1.98, 80)
            pts = [ax_e2.c2p(x, min(4.45, lam * math.exp(-lam * x))) for x in xs]
            return VMobject(color=GREEN, stroke_width=4.5).set_points_smoothly(pts)

        def dyn_label():
            lam = lam_tr.get_value()
            note_s = "λ nhỏ → Lệch phải mạnh (sự kiện hiếm)" if lam < 2.2 else ("λ trung bình → Bắt đầu tròn đỉnh" if lam < 5.5 else "λ lớn → Gần như hình CHUÔNG đối xứng!")
            return para(f"λ = {lam:.1f} sự kiện/giờ  |  Thời gian chờ TB = {60/lam:.1f} phút\n{note_s}", 21, GOLD, y=-4.9, w=7.6)

        live_p = always_redraw(dyn_poisson)
        live_e = always_redraw(dyn_exp)
        live_l = always_redraw(dyn_label)

        self.play(Create(ax_p2), Create(ax_e2), FadeIn(live_p), FadeIn(live_e), FadeIn(live_l), run_time=1.0)
        self.wait(0.8)
        self.play(lam_tr.animate.set_value(3.0), run_time=3.5, rate_func=smooth)
        self.wait(1.0)
        self.play(lam_tr.animate.set_value(9.0), run_time=4.5, rate_func=smooth)
        self.wait(1.4)
        self.play(lam_tr.animate.set_value(1.2), run_time=3.0, rate_func=smooth)
        self.wait(2.0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
