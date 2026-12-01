import json, math, os
import numpy as np
from common import *


class BinomialWhereAndShape(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        # Intro
        intro_card(
            self,
            "CHƯƠNG 00 · BÀI 0.2 (VIDEO 3/3)",
            "Băng chuyền Nhà máy &\nVì sao Binomial có hình Vòm?",
            "Từ phép thử thực tế đến hình dạng phân phối",
            hold=2.0,
        )

        # =====================================================================
        # SCENE 1: Conveyor belt factory inspection (Where Binomial appears!)
        # =====================================================================
        mark("s1")
        c = cap("Ở đâu xuất hiện? Băng chuyền kiểm định chip", 28, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        belt = RoundedRectangle(width=7.8, height=1.25, corner_radius=0.2,
                                color=DIM, fill_color=CELL, fill_opacity=0.95).move_to([0, 2.3, 0])
        rollers = VGroup(*[Circle(radius=0.22, color=DIM, stroke_width=2.5).move_to([-3.2 + i * 1.28, 1.45, 0]) for i in range(6)])
        scanner = RoundedRectangle(width=1.35, height=1.75, corner_radius=0.15,
                                   color=BLUE, fill_color="#122238", fill_opacity=0.5, stroke_width=3).move_to([0, 2.3, 0])
        scan_lbl = para("MÁY QUÉT\np(lỗi) = 0.30", 19, BLUE, y=3.75, w=3.4)
        laser = Line([0, 3.05, 0], [0, 1.55, 0], color=RED, stroke_width=3).set_opacity(0.0)

        note = para("Mỗi con chip đi qua máy quét là 1 phép thử Bernoulli độc lập:\nLỗi (X = 1, xác suất p = 0.3) hoặc Đạt (X = 0, xác suất 0.7)", 21, WHITE, y=0.2, w=7.6)

        # Live batch readout + 10 slot indicators
        slots = VGroup(*[
            Square(side_length=0.58, color=DIM, fill_color=CELL, fill_opacity=0.9, stroke_width=2)
            .move_to([-3.15 + i * 0.70, -1.35, 0])
            for i in range(10)
        ])
        slot_nums = VGroup(*[
            Text(str(i + 1), font=FONT, font_size=15, color=DIM).next_to(slots[i], DOWN, buff=0.1)
            for i in range(10)
        ])
        cnt_box = RoundedRectangle(width=7.4, height=1.1, corner_radius=0.18, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -2.95, 0])
        cnt_txt = para("Lô 1 (n = 10 chip):  Số chip lỗi K = 0", 24, GOLD, y=-2.95, w=7.0)

        self.play(
            FadeIn(belt), FadeIn(rollers), FadeIn(scanner), FadeIn(scan_lbl),
            FadeIn(note), FadeIn(slots), FadeIn(slot_nums), FadeIn(cnt_box), FadeIn(cnt_txt),
            run_time=1.4,
        )

        # Run 10 real chips across the conveyor belt!
        outcomes = [0, 1, 0, 0, 1, 0, 0, 0, 1, 0]  # K = 3 defects
        k_so_far = 0
        for idx, res in enumerate(outcomes):
            chip = RoundedRectangle(width=0.72, height=0.72, corner_radius=0.1,
                                    color=WHITE, fill_color="#2a2d38", fill_opacity=1.0, stroke_width=2.5).move_to([-3.6, 2.3, 0])
            chip_lbl = Text(f"#{idx+1}", font=FONT, font_size=18, color=WHITE).move_to(chip)
            chip_g = VGroup(chip, chip_lbl)
            self.add(chip_g)
            # Glide to scanner
            self.play(chip_g.animate.move_to([0, 2.3, 0]), *[r.animate.rotate(-PI/2) for r in rollers], run_time=0.42, rate_func=linear)
            # Flash laser & classify
            col = RED if res == 1 else GREEN
            sym = "✗" if res == 1 else "✓"
            k_so_far += res
            new_cnt = para(f"Lô 1 (n = 10 chip):  Số chip lỗi K = {k_so_far}", 24, GOLD, y=-2.95, w=7.0)
            mark_t = Text(sym, font=FONT, font_size=24, color=col).move_to(slots[idx])
            self.play(
                laser.animate.set_opacity(0.9),
                chip.animate.set_stroke(col, width=4).set_fill(col, opacity=0.35),
                slots[idx].animate.set_stroke(col, width=3).set_fill(col, opacity=0.25),
                FadeIn(mark_t, scale=1.3),
                Transform(cnt_txt, new_cnt),
                run_time=0.30,
            )
            self.play(
                laser.animate.set_opacity(0.0),
                chip_g.animate.move_to([3.7, 2.3, 0]).set_opacity(0.0),
                run_time=0.35,
                rate_func=linear,
            )
            self.remove(chip_g)

        res_note = para("Kết thúc Lô 1: thu được K = 3 chip lỗi trong 10 chip.\nLặp lại 60 lô hàng → biểu đồ Binomial tự hình thành!", 22, GREEN, y=-4.55, w=7.6)
        self.play(FadeIn(res_note), run_time=0.9)
        self.wait(1.4)

        # =====================================================================
        # SCENE 2: Live 60-batch simulation growing empirical Binomial histogram
        # =====================================================================
        mark("s2")
        wipe(self, keep=[c], rt=0.5)
        c = swap_cap(self, c, cap("Mô phỏng 60 lô hàng (n = 10, p = 0.3)", 29, BLUE))

        axes = Axes(
            x_range=[-0.6, 10.6, 1], y_range=[0, 0.35, 0.05],
            x_length=7.6, y_length=5.4,
            axis_config={"color": DIM, "include_tip": False},
        ).move_to([0, 0.9, 0])
        x_lbls = VGroup(*[
            Text(str(k), font=FONT, font_size=18, color=DIM).next_to(axes.c2p(k, 0), DOWN, buff=0.14)
            for k in range(11)
        ])
        x_title = para("Số chip lỗi K trong mỗi lô 10 chip", 20, DIM, y=-2.35, w=7.0)
        sim_stat = para("Đã kiểm tra: 0 / 60 lô", 24, GOLD, y=-3.2, w=7.2)

        # Theoretical Binomial(10, 0.3) outline bars (initially hidden)
        theo_p = [math.comb(10, k) * (0.3**k) * (0.7**(10 - k)) for k in range(11)]
        unit_h = 5.4 / 0.35

        emp_counts = [0] * 11
        emp_bars = VGroup(*[
            Rectangle(width=0.52, height=0.02, color=BLUE, fill_color=BLUE, fill_opacity=0.72, stroke_width=1.5)
            .move_to(axes.c2p(k, 0) + UP * 0.01)
            for k in range(11)
        ])

        self.play(Create(axes), FadeIn(x_lbls), FadeIn(x_title), FadeIn(sim_stat), FadeIn(emp_bars), run_time=1.0)

        rng = np.random.default_rng(2026)
        batches = rng.binomial(10, 0.3, size=60)

        # Animate first 12 batches individually with falling glowing dot, then in bursts of 4!
        for b_idx in range(12):
            k_val = int(batches[b_idx])
            emp_counts[k_val] += 1
            total_b = b_idx + 1
            drop = Dot(axes.c2p(k_val, 0.33), radius=0.11, color=GOLD)
            anims = [drop.animate.move_to(axes.c2p(k_val, min(0.34, emp_counts[k_val] / max(total_b, 10))))]
            for k in range(11):
                frac = emp_counts[k] / max(total_b, 12)
                nh = max(0.02, min(5.3, frac * unit_h))
                target_r = Rectangle(width=0.52, height=nh, color=BLUE, fill_color=BLUE, fill_opacity=0.75, stroke_width=1.5)
                target_r.move_to(axes.c2p(k, 0) + UP * (nh / 2))
                anims.append(Transform(emp_bars[k], target_r))
            new_st = para(f"Đã kiểm tra: {total_b} / 60 lô  |  Lô mới: K = {k_val}", 23, GOLD, y=-3.2, w=7.2)
            anims.append(Transform(sim_stat, new_st))
            self.play(*anims, run_time=0.45)
            self.remove(drop)

        for start in range(12, 60, 4):
            chunk = batches[start:start + 4]
            drops = VGroup()
            for k_val in chunk:
                emp_counts[int(k_val)] += 1
                drops.add(Dot(axes.c2p(int(k_val), 0.33), radius=0.09, color=GOLD))
            total_b = start + len(chunk)
            anims = [FadeIn(drops)]
            for k in range(11):
                frac = emp_counts[k] / total_b
                nh = max(0.02, min(5.3, frac * unit_h))
                target_r = Rectangle(width=0.52, height=nh, color=BLUE, fill_color=BLUE, fill_opacity=0.75, stroke_width=1.5)
                target_r.move_to(axes.c2p(k, 0) + UP * (nh / 2))
                anims.append(Transform(emp_bars[k], target_r))
            new_st = para(f"Đã kiểm tra: {total_b} / 60 lô  |  Trung bình mẫu ≈ {np.mean(batches[:total_b]):.2f}", 23, GOLD, y=-3.2, w=7.2)
            anims.append(Transform(sim_stat, new_st))
            self.play(*anims, run_time=0.45)
            self.remove(drops)

        # Overlay theoretical Binomial(10, 0.3) curve
        theo_pts = [axes.c2p(k, theo_p[k]) for k in range(11)]
        theo_curve = VMobject(color=GOLD, stroke_width=4.5).set_points_smoothly(theo_pts)
        theo_dots = VGroup(*[Dot(pt, radius=0.08, color=GOLD) for pt in theo_pts])
        match_txt = para("Đường vàng là lý thuyết Binomial(10, 0.3): khớp sát thực nghiệm!\nĐỉnh tập trung quanh E[K] = n·p = 3.0 chip lỗi.", 21, GOLD, y=-4.55, w=7.6)
        self.play(Create(theo_curve), FadeIn(theo_dots), FadeIn(match_txt), run_time=1.8)
        self.wait(1.8)

        # =====================================================================
        # SCENE 3: WHY the bell/arch shape? Tug-of-war: C(n,k) vs p^k(1-p)^{n-k}
        # =====================================================================
        mark("s3")
        wipe(self, keep=[c], rt=0.5)
        c = swap_cap(self, c, cap("Vì sao có hình vòm? Cuộc kéo co 2 lực!", 28, GOLD))

        card_l = RoundedRectangle(width=3.7, height=2.5, corner_radius=0.2, color=GREEN, fill_color=CELL, fill_opacity=0.94).move_to([-2.0, 3.3, 0])
        card_r = RoundedRectangle(width=3.7, height=2.5, corner_radius=0.2, color=RED, fill_color=CELL, fill_opacity=0.94).move_to([2.0, 3.3, 0])
        tl = para("LỰC 1: Số cách chọn\nC(10, k)\n\nk = 0 → chỉ 1 cách\nk = 5 → 252 cách!\n→ Kéo mạnh về GIỮA", 19, GREEN, x=-2.0, y=3.3, w=3.3)
        tr = para("LỰC 2: Xác suất 1 chuỗi\npᵏ · (1−p)¹⁰⁻ᵏ\n\np nhỏ → phạt k lớn\np lớn → đẩy về k lớn\n→ Kéo đỉnh về n·p", 19, RED, x=2.0, y=3.3, w=3.3)
        self.play(FadeIn(card_l), FadeIn(tl), FadeIn(card_r), FadeIn(tr), run_time=1.5)

        # Bar chart showing C(10,k) normalized vs Binomial(10,0.3)
        ax2 = Axes(x_range=[-0.5, 10.5, 1], y_range=[0, 280, 50], x_length=7.4, y_length=3.6,
                   axis_config={"color": DIM, "include_tip": False}).move_to([0, -0.7, 0])
        c_vals = [math.comb(10, k) for k in range(11)]
        c_bars = VGroup(*[
            Rectangle(width=0.5, height=max(0.05, v * (3.6 / 280)), color=GREEN, fill_color=GREEN, fill_opacity=0.7)
            .move_to(ax2.c2p(k, 0) + UP * (max(0.05, v * (3.6 / 280)) / 2))
            for k, v in enumerate(c_vals)
        ])
        c_lbls = VGroup(*[
            Text(str(c_vals[k]), font=FONT, font_size=14, color=WHITE).next_to(c_bars[k], UP, buff=0.07)
            for k in range(11)
        ])
        cap_c = para("Số chuỗi nhị phân độ dài 10 có đúng k số 1: đỉnh khổng lồ ở giữa (252)!", 20, GREEN, y=-3.2, w=7.6)
        self.play(Create(ax2), LaggedStart(*[FadeIn(b, shift=UP*0.2) for b in c_bars], lag_ratio=0.08), FadeIn(c_lbls), FadeIn(cap_c), run_time=2.2)
        self.wait(1.6)

        # Multiply by p^k (1-p)^{10-k} -> morphs into Binomial(10, 0.3)
        b_bars = VGroup(*[
            Rectangle(width=0.5, height=max(0.05, theo_p[k] * (3.6 / 0.30)), color=GOLD, fill_color=GOLD, fill_opacity=0.82)
            .move_to(ax2.c2p(k, 0) + UP * (max(0.05, theo_p[k] * (3.6 / 0.30)) / 2))
            for k in range(11)
        ])
        cap_b = para("Nhân thêm trọng số pᵏ(1−p)¹⁰⁻ᵏ (p = 0.3): đỉnh bị kéo lệch trái về k = 3!", 20, GOLD, y=-3.2, w=7.6)
        self.play(FadeOut(c_lbls), Transform(c_bars, b_bars), Transform(cap_c, cap_b), run_time=2.2)
        self.wait(1.8)

        # =====================================================================
        # SCENE 4: Smooth continuous ValueTracker sweep of p from 0.08 to 0.92
        # =====================================================================
        mark("s4")
        wipe(self, keep=[c], rt=0.5)
        c = swap_cap(self, c, cap("Trượt p từ 0.08 → 0.50 → 0.92: Hình dạng đổi ra sao?", 26, BLUE))

        p_tracker = ValueTracker(0.08)
        ax3 = Axes(x_range=[-0.6, 10.6, 1], y_range=[0, 0.45, 0.1], x_length=7.6, y_length=5.4,
                   axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.8, 0])
        x3_lbls = VGroup(*[
            Text(str(k), font=FONT, font_size=18, color=DIM).next_to(ax3.c2p(k, 0), DOWN, buff=0.14)
            for k in range(11)
        ])

        def make_binom_bars():
            p = p_tracker.get_value()
            col = RED if p < 0.25 else (GREEN if p > 0.75 else BLUE)
            g = VGroup()
            for k in range(11):
                pr = math.comb(10, k) * (p**k) * ((1.0 - p)**(10 - k))
                h = max(0.02, pr * (5.4 / 0.45))
                r = Rectangle(width=0.52, height=h, color=col, fill_color=col, fill_opacity=0.78, stroke_width=1.5)
                r.move_to(ax3.c2p(k, 0) + UP * (h / 2))
                g.add(r)
            # Mean marker triangle on x-axis
            mu = 10.0 * p
            tri = Triangle(color=GOLD, fill_color=GOLD, fill_opacity=1.0).scale(0.16).move_to(ax3.c2p(mu, -0.035))
            g.add(tri)
            return g

        def make_readout():
            p = p_tracker.get_value()
            mu = 10.0 * p
            sd = math.sqrt(10.0 * p * (1.0 - p))
            regime = "Lệch PHẢI (sự kiện hiếm)" if p < 0.28 else ("ĐỐI XỨNG (đồng xu cân)" if p <= 0.72 else "Lệch TRÁI (tỷ lệ đạt cao)")
            col = RED if p < 0.28 else (BLUE if p <= 0.72 else GREEN)
            return para(f"p = {p:.2f}  |  E[K] = {mu:.1f}  |  SD = {sd:.2f}\nDáng phân phối: {regime}", 22, col, y=-3.2, w=7.6)

        live_bars = always_redraw(make_binom_bars)
        live_info = always_redraw(make_readout)

        self.play(Create(ax3), FadeIn(x3_lbls), FadeIn(live_bars), FadeIn(live_info), run_time=1.0)
        self.wait(1.0)
        self.play(p_tracker.animate.set_value(0.50), run_time=4.5, rate_func=smooth)
        self.wait(1.4)
        self.play(p_tracker.animate.set_value(0.92), run_time=4.5, rate_func=smooth)
        self.wait(1.4)
        self.play(p_tracker.animate.set_value(0.30), run_time=3.0, rate_func=smooth)

        # Closing lock-in box
        mark("s5")
        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.25, 0])
        form = para("Binomial(n, p): Đếm số thành công trong n phép thử độc lập\nP(K = k) = C(n, k)·pᵏ·(1−p)ⁿ⁻ᵏ   |   Kéo co: C(n,k) ↔ pᵏ(1−p)ⁿ⁻ᵏ", 20, GOLD, y=-5.25, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
