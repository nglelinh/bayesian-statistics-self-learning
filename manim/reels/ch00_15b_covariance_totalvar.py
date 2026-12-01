import json, os
import numpy as np
from common import *

class CovarianceTotalVariance(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.15 (VIDEO 2/2)", "Hiệp phương sai, Tương quan &\nĐịnh luật Phương sai Toàn phần")
        c = cap("Hiệp phương sai & Định luật Phương sai Toàn phần", 29, GOLD)
        self.add(c)

        # S1: 4-quadrant covariance geometry
        t0 = start_vo("s1")
        axes = Axes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], x_length=6.0, y_length=4.4,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.3, 0])
        rng = np.random.default_rng(15)
        pts_pos = rng.multivariate_normal([0, 0], [[1.0, 0.85], [0.85, 1.0]], 50)
        dots = VGroup(*[Dot(axes.c2p(x, y), radius=0.07, color=GREEN if x*y >= 0 else RED) for x, y in pts_pos if abs(x)<2.8 and abs(y)<2.8])
        st = para("Góc phần tư I & III có (x−x̄)(y−ȳ) > 0 (xanh) → Hiệp phương sai Cov(X, Y) dương!", 21, GREEN, y=-1.5, w=7.6)
        self.play(Create(axes), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.02), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Negative covariance
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Khi X tăng mà Y giảm: Đa số chấm rơi góc II & IV → Cov < 0", 26, RED))
        pts_neg = rng.multivariate_normal([0, 0], [[1.0, -0.85], [-0.85, 1.0]], 50)
        dots_neg = VGroup(*[Dot(axes.c2p(x, y), radius=0.07, color=GREEN if x*y >= 0 else RED) for x, y in pts_neg if abs(x)<2.8 and abs(y)<2.8])
        st2 = para("Các chấm đỏ ở góc II & IV kéo tổng (x−x̄)(y−ȳ) về âm → Cov(X, Y) < 0!", 21, RED, y=-1.5, w=7.6)
        self.play(FadeOut(dots), FadeIn(dots_neg), ReplacementTransform(st, st2), run_time=2.2)
        dots = dots_neg; st = st2
        end_vo("s2", t0)

        # S3: Covariance depends on units -> divide by sigma_X * sigma_Y to get rho in [-1, 1]
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Chuẩn hóa thành Hệ số tương quan ρ = Cov(X,Y)/(σₓ·σᵧ)", 27, BLUE))
        st3 = para("Cov phụ thuộc đơn vị (đổi m sang cm làm Cov nhân 100), còn ρ ∈ [−1, 1] luôn không thứ nguyên!", 21, BLUE, y=-1.5, w=7.6)
        self.play(ReplacementTransform(st, st3), run_time=1.8)
        st = st3
        end_vo("s3", t0)

        # S4: Law of Total Expectation (Tower property): E[Y] = E[E[Y|theta]]
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Định luật Kỳ vọng Toàn phần: E[Y] = E[ E[Y | θ] ]", 28, GOLD))
        st4 = para("Muốn tính kỳ vọng dự báo Y: tính trung bình có điều kiện theo từng nhóm θ, rồi lấy trung bình theo θ!", 21, GOLD, y=-1.5, w=7.6)
        self.play(ReplacementTransform(st, st4), run_time=1.8)
        st = st4
        end_vo("s4", t0)

        # S5: Law of Total Variance (Eve's Law): Var(Y) = E[Var(Y|theta)] + Var(E[Y|theta])
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Định luật Phương sai Toàn phần: Tách 2 nguồn Bất định!", 27, GREEN))
        box_tv = RoundedRectangle(width=7.6, height=1.8, corner_radius=0.2, color=GREEN, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.2, 0])
        tv_txt = para("Var(Y) = E[Var(Y | θ)]  +  Var(E[Y | θ])\n= Nhiễu nội tại (Aleatoric)  +  Bất định tham số (Epistemic)!", 21, WHITE, y=-3.2, w=7.1)
        self.play(FadeIn(box_tv), FadeIn(tv_txt), run_time=2.2)
        end_vo("s5", t0)

        # S6: Hierarchical Bayes uses Total Variance to define ICC!
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Cầu nối Bayes phân cấp: Hệ số ICC = Var giữa nhóm / Tổng Var", 26, BLUE))
        st6 = para("Định luật này tách rõ bao nhiêu % biến thiên đến từ khác biệt giữa các nhóm vs nhiễu bên trong nhóm!", 21, BLUE, y=-1.5, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Zero covariance does NOT imply independence! (y = x^2)
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Cảnh báo kinh điển: Cov(X, Y) = 0 chưa chắc đã Độc lập!", 27, RED))
        st7 = para("Với Y = X² đối xứng quanh 0, Cov(X, Y) = 0 hoàn toàn dù Y phụ thuộc tuyệt đối vào X!", 21, RED, y=-1.5, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.4, 0])
        form = para("Cov(X, Y) = E[XY] − E[X]E[Y]   |   ρ ∈ [−1, 1]\nVar(Y) = E[Var(Y|θ)] + Var(E[Y|θ])  (Nền tảng Bayes phân cấp!)", 21, GOLD, y=-5.4, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
