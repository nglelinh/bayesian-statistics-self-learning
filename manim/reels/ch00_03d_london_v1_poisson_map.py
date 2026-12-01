import json, math, os
import numpy as np
from common import *


class LondonV1PoissonMap(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 00 · BÀI 0.3 (VÍ DỤ KINH ĐIỂN)",
            "Bom bay V-1 ở London (1944) &\nKỵ binh Phổ (1898)",
            "Hai dữ liệu lịch sử chứng minh sức mạnh của Poisson",
            hold=2.0,
        )

        # =====================================================================
        # SCENE 1: 1944 South London 24x24 grid (576 squares, 537 V-1 hits!)
        # =====================================================================
        mark("s1")
        c = cap("London 1944: Bom V-1 có nhắm trúng cụm mục tiêu không?", 25, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        sub1 = para("R. D. Clarke (1946) chia 144 km² Nam London thành lưới 24×24 = 576 ô (0.25 km²/ô)\nvà đếm 537 quả bom bay V-1 rơi xuống — trung bình λ = 537/576 ≈ 0.932 quả/ô!", 19, WHITE, y=4.7, w=7.6)

        # Build 12x12 visual grid representing the 24x24 map cleanly (144 visible tiles, clearly labeled)
        n_side = 12
        cell_sz = 0.48
        grid = VGroup()
        origin_x = -(n_side - 1) * cell_sz / 2.0
        origin_y = 3.25
        for r in range(n_side):
            for col_i in range(n_side):
                sq = Square(side_length=cell_sz * 0.92, color=DIM, fill_color=CELL, fill_opacity=0.95, stroke_width=0.9)
                sq.move_to([origin_x + col_i * cell_sz, origin_y - r * cell_sz, 0])
                grid.add(sq)

        legend = para("Màu ô:  Xám = 0 quả  |  Xanh = 1  |  Vàng = 2  |  Đỏ = 3+ quả (cụm dày!)", 18, DIM, y=-2.85, w=7.6)
        self.play(FadeIn(sub1), FadeIn(grid), FadeIn(legend), run_time=1.2)

        # Drop 134 random hits onto the 12x12 representative map (same density lambda = 0.932!)
        rng = np.random.default_rng(1944)
        hit_counts = [0] * (n_side * n_side)
        all_hits = rng.integers(0, n_side * n_side, size=134)

        def color_for_cnt(k):
            if k == 0:
                return CELL
            if k == 1:
                return "#244c7a"
            if k == 2:
                return "#b58d22"
            return "#c93b3b"

        # Animate hits landing in 7 brisk waves so viewers see "clusters" emerge purely by chance!
        for w_i in range(7):
            chunk = all_hits[w_i * 19 : (w_i + 1) * 19]
            flashes = VGroup()
            anims = []
            for idx in chunk:
                hit_counts[int(idx)] += 1
                flashes.add(Dot(grid[int(idx)].get_center(), radius=0.07, color=RED))
                anims.append(grid[int(idx)].animate.set_fill(color_for_cnt(hit_counts[int(idx)]), opacity=0.95))
            self.play(FadeIn(flashes), *anims, run_time=0.45)
            self.remove(flashes)

        clust_note = para("Người dân thấy vài ô đỏ (3–5 quả) liền tin Đức ngắm bắn theo cụm!\nHãy kiểm tra bằng số liệu thật của Clarke (1946) với Poisson(λ = 0.932):", 20, GOLD, y=-4.15, w=7.6)
        self.play(FadeIn(clust_note), run_time=1.0)
        self.wait(1.6)

        # =====================================================================
        # SCENE 2: Exact Clarke (1946) data vs Poisson(0.932) bars!
        # =====================================================================
        mark("s2")
        wipe(self, keep=[c], rt=0.5)
        c = swap_cap(self, c, cap("Số liệu thật Clarke (1946) vs Dự báo Poisson(0.932)", 25, BLUE))

        # Verified exact counts from R. D. Clarke (1946)
        obs = [229, 211, 93, 35, 7, 1]
        exp = [226.74, 211.39, 98.54, 30.62, 7.14, 1.57]
        labels = ["0", "1", "2", "3", "4", "5+"]
        assert sum(obs) == 576

        ax = Axes(x_range=[-0.6, 5.6, 1], y_range=[0, 260, 50], x_length=7.4, y_length=5.4,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.7, 0])
        x_lbls = VGroup(*[Text(lb, font=FONT, font_size=18, color=DIM).next_to(ax.c2p(i, 0), DOWN, buff=0.14) for i, lb in enumerate(labels)])
        x_t = para("Số quả bom V-1 rơi vào mỗi ô (tổng 576 ô)", 19, DIM, y=-2.55, w=7.2)

        obs_bars = VGroup()
        exp_bars = VGroup()
        val_lbls = VGroup()
        for i in range(6):
            ho = max(0.05, obs[i] * (5.4 / 260.0))
            he = max(0.05, exp[i] * (5.4 / 260.0))
            ro = Rectangle(width=0.40, height=ho, color=BLUE, fill_color=BLUE, fill_opacity=0.82).move_to(ax.c2p(i - 0.21, 0) + UP * (ho / 2))
            re_b = Rectangle(width=0.40, height=he, color=GOLD, fill_color=GOLD, fill_opacity=0.82).move_to(ax.c2p(i + 0.21, 0) + UP * (he / 2))
            obs_bars.add(ro)
            exp_bars.add(re_b)
            val_lbls.add(Text(f"{obs[i]}", font=FONT, font_size=15, color=BLUE).next_to(ro, UP, buff=0.07))
            val_lbls.add(Text(f"{exp[i]:.0f}", font=FONT, font_size=15, color=GOLD).next_to(re_b, UP, buff=0.07))

        leg2 = para("Xanh = Số ô THỰC TẾ (1944)   |   Vàng = Dự báo POISSON(λ = 0.932)", 20, WHITE, y=4.05, w=7.6)
        verdict = para("Khớp gần như tuyệt đối (229 vs 227, 211 vs 211, 7 vs 7)!\nKết luận tình báo Anh: Bom V-1 rơi NGẪU NHIÊN — chưa có hệ dẫn đường chính xác!", 20, GREEN, y=-4.0, w=7.6)

        self.play(Create(ax), FadeIn(x_lbls), FadeIn(x_t), FadeIn(leg2), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(b, shift=UP*0.3) for b in obs_bars], lag_ratio=0.14), run_time=1.5)
        self.play(LaggedStart(*[FadeIn(b, shift=UP*0.3) for b in exp_bars], lag_ratio=0.14), FadeIn(val_lbls), run_time=1.5)
        self.play(FadeIn(verdict), run_time=1.0)
        self.wait(2.2)

        # =====================================================================
        # SCENE 3: Bortkiewicz (1898) Prussian Cavalry Horse-Kick Data!
        # =====================================================================
        mark("s3")
        wipe(self, keep=[c], rt=0.5)
        c = swap_cap(self, c, cap("1898: Dữ liệu Kỵ binh Phổ (Bortkiewicz, λ = 0.61)", 25, GOLD))

        # Exact verified counts: 200 corps-years (10 corps x 20 years), 122 deaths
        h_obs = [109, 65, 22, 3, 1]
        h_exp = [108.7, 66.3, 20.2, 4.1, 0.6]
        assert sum(h_obs) == 200 and sum(k * v for k, v in enumerate(h_obs)) == 122

        ax2 = Axes(x_range=[-0.6, 4.6, 1], y_range=[0, 130, 25], x_length=7.4, y_length=5.0,
                   axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.8, 0])
        x2_lbls = VGroup(*[Text(f"{k} ca", font=FONT, font_size=17, color=DIM).next_to(ax2.c2p(k, 0), DOWN, buff=0.14) for k in range(5)])
        sub3 = para("200 quân đoàn-năm (10 quân đoàn × 20 năm), 122 lính bị ngựa đá tử vong (λ = 0.61)", 19, WHITE, y=4.1, w=7.6)

        ho_bars, he_bars, hl = VGroup(), VGroup(), VGroup()
        for k in range(5):
            h1 = max(0.05, h_obs[k] * (5.0 / 130.0))
            h2 = max(0.05, h_exp[k] * (5.0 / 130.0))
            r1 = Rectangle(width=0.42, height=h1, color=RED, fill_color=RED, fill_opacity=0.8).move_to(ax2.c2p(k - 0.22, 0) + UP * (h1 / 2))
            r2 = Rectangle(width=0.42, height=h2, color=GOLD, fill_color=GOLD, fill_opacity=0.8).move_to(ax2.c2p(k + 0.22, 0) + UP * (h2 / 2))
            ho_bars.add(r1); he_bars.add(r2)
            hl.add(Text(f"{h_obs[k]}", font=FONT, font_size=15, color=RED).next_to(r1, UP, buff=0.07))
            hl.add(Text(f"{h_exp[k]:.1f}", font=FONT, font_size=15, color=GOLD).next_to(r2, UP, buff=0.07))

        take = para("Có 1 năm ghi nhận tới 4 ca tử vong — tưởng là do kỷ luật kém,\nnhưng Poisson(0.61) dự báo 0.6 năm như vậy xảy ra hoàn toàn do ngẫu nhiên!", 20, GOLD, y=-3.85, w=7.6)
        self.play(Create(ax2), FadeIn(x2_lbls), FadeIn(sub3), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(b, shift=UP*0.3) for b in ho_bars], lag_ratio=0.15),
                  LaggedStart(*[FadeIn(b, shift=UP*0.3) for b in he_bars], lag_ratio=0.15),
                  FadeIn(hl), run_time=2.0)
        self.play(FadeIn(take), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
