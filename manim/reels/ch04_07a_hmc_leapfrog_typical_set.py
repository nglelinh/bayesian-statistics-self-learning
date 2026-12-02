import json, math, os
import numpy as np
from common import *


class HmcLeapfrogTypicalSet(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 04 · BÀI 4.7 (MCMC HIỆN ĐẠI)",
            "HMC & NUTS trong PyMC / NumPyro:\nTrượt trên Tập Điển hình nhờ Động lượng!",
            "Vì sao HMC bỏ xa Random Walk Metropolis ở hàng nghìn chiều",
            hold=2.0,
        )

        mark("s1")
        c = cap("Ở số chiều cao, xác suất tập trung ở 'vành đai' TẬP ĐIỂN HÌNH!", 21, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        # 2D ring representing the high-dimensional Typical Set (not the mode at origin!)
        ring_out = Circle(radius=2.3, color=BLUE, fill_color=BLUE, fill_opacity=0.14, stroke_width=2.5).move_to([0, 1.0, 0])
        ring_in = Circle(radius=1.55, color=BLUE, fill_color=BG_COLOR if "BG_COLOR" in globals() else "#0e0e10", fill_opacity=0.95, stroke_width=2.5).move_to([0, 1.0, 0])
        mode_dot = Dot([0, 1.0, 0], radius=0.09, color=DIM)
        mode_lbl = Text("Đỉnh Mode (thể tích ~ 0!)", font=FONT, font_size=16, color=DIM).next_to(mode_dot, DOWN, buff=0.12)
        ring_lbl = Text("Tập Điển hình (Typical Set)", font=FONT, font_size=18, color=BLUE).move_to([0, 3.65, 0])

        self.play(FadeIn(ring_out), FadeIn(ring_in), FadeIn(mode_dot), FadeIn(mode_lbl), FadeIn(ring_lbl), run_time=1.4)

        # Random walk (red tiny jitter) vs HMC Leapfrog gliding smoothly around the ring (gold)!
        mark("s2")
        rw_pts = [[1.92, 1.0, 0]]
        rng = np.random.default_rng(407)
        cx, cy = 1.92, 1.0
        for _ in range(18):
            cx += float(rng.normal(0, 0.13))
            cy += float(rng.normal(0, 0.13))
            rw_pts.append([cx, cy, 0])
        rw_path = VMobject(color=RED, stroke_width=3).set_points_as_corners(rw_pts)
        st = para("Random Walk (Đỏ): Dò dẫm từng bước ngắn, dễ rơi khỏi vành đai!", 19, RED, y=-2.3, w=7.6)
        self.play(Create(rw_path), FadeIn(st), run_time=2.4)
        self.wait(1.2)

        mark("s3")
        c = swap_cap(self, c, cap("HMC (Leapfrog): Dùng Gradient + Động lượng lướt dọc vành đai!", 21, GREEN))
        angs = np.linspace(0, 1.65 * math.pi, 40)
        hmc_pts = [[(1.92 + 0.18 * math.sin(3 * a)) * math.cos(a), 1.0 + (1.92 + 0.18 * math.sin(3 * a)) * math.sin(a), 0] for a in angs]
        hmc_path = VMobject(color=GOLD, stroke_width=4.5).set_points_smoothly(hmc_pts)
        puck = Dot(hmc_pts[0], radius=0.14, color=GREEN)
        st2 = para("HMC / NUTS (Vàng): Phóng viên bi có động lượng — trượt xa cả vòng\nchỉ trong 1 bước nhảy mà tỷ lệ chấp nhận vẫn > 90%!", 19, GREEN, y=-2.3, w=7.6)

        self.play(FadeIn(puck), Create(hmc_path), MoveAlongPath(puck, hmc_path), ReplacementTransform(st, st2), run_time=4.5, rate_func=smooth)
        self.wait(1.6)

        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -4.65, 0])
        form = para("NUTS (No-U-Turn Sampler) tự dừng ngay trước khi quỹ đạo quay đầu!\nKết hợp Pathfinder warm-start + BlackJAX GPU → Chạy mô hình hàng triệu tham số!", 18, GOLD, y=-4.65, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
