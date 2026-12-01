import json, os, math
import numpy as np
from common import *

class EigenCovarianceEllipse(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.5) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Trị riêng, Vector riêng & Đám mây Hiệp phương sai Σ", 28, GOLD)
        self.add(c)

        # S1: Correlated 2D posterior scatter cloud
        t0 = start_vo("s1")
        axes = Axes(x_range=[-4, 4, 1], y_range=[-4, 4, 1], x_length=6.4, y_length=5.4,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.0, 0])
        rng = np.random.default_rng(9)
        cov = np.array([[1.4, 1.05], [1.05, 1.1]])
        pts = rng.multivariate_normal([0, 0], cov, 120)
        dots = VGroup(*[Dot(axes.c2p(x, y), radius=0.055, color=BLUE).set_opacity(0.75) for x, y in pts if abs(x)<3.8 and abs(y)<3.8])
        st = para("Đám mây hậu nghiệm 2D của (β₀, β₁): các mẫu nghiêng chéo vì hai tham số tương quan!", 22, WHITE, y=-2.2)
        self.play(Create(axes), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.02), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Eigenvectors of Sigma -> major & minor axes of uncertainty!
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Vector riêng v₁, v₂ chỉ đúng hai trục chính của Elip!", 29, GOLD))
        vals, vecs = np.linalg.eigh(cov)
        v1 = vecs[:, 1] * math.sqrt(vals[1]) * 2.0
        v2 = vecs[:, 0] * math.sqrt(vals[0]) * 2.0
        a1 = Arrow(axes.c2p(0, 0), axes.c2p(v1[0], v1[1]), buff=0, color=GOLD, stroke_width=6)
        a2 = Arrow(axes.c2p(0, 0), axes.c2p(v2[0], v2[1]), buff=0, color=RED, stroke_width=6)
        st2 = para("Vector riêng v₁ (vàng) là hướng bất định lớn nhất; v₂ (đỏ) vuông góc và hẹp nhất!", 22, GOLD, y=-2.2)
        self.play(GrowArrow(a1), GrowArrow(a2), ReplacementTransform(st, st2), run_time=2.2)
        st = st2
        end_vo("s2", t0)

        # S3: Eigenvalue equation A*v = lambda*v
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Phương trình đặc trưng: Σ·v = λ·v (Không xoay, chỉ co dãn!)", 27, GREEN))
        st3 = para("Mọi vector bình thường bị Σ bẻ xoay hướng; riêng vector riêng v chỉ bị kéo dài đúng λ lần!", 22, GREEN, y=-2.2)
        self.play(ReplacementTransform(st, st3), run_time=2.0)
        st = st3
        end_vo("s3", t0)

        # S4: Condition number lambda_max / lambda_min & MCMC speed
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Tỷ số điều kiện λ_max / λ_min quyết định tốc độ MCMC!", 27, RED))
        st4 = para("Khi elip quá dẹt (λ₁ ≫ λ₂), thuật toán lấy mẫu bị dội vách liên tục → cần chuẩn hóa dữ liệu!", 21, RED, y=-2.2)
        self.play(ReplacementTransform(st, st4), run_time=2.0)
        st = st4
        end_vo("s4", t0)

        # S5: Mahalanobis distance & Cholesky decomposition L*L^T = Sigma
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Phân rã Cholesky Σ = L·Lᵀ để rút mẫu nhanh trong Python", 27, BLUE))
        st5 = para("Nhân nhiễu chuẩn độc lập z ~ N(0, I) với ma trận tam giác L cho ngay mẫu tương quan L·z!", 22, BLUE, y=-2.2)
        self.play(ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s5", t0)

        # S6: PCA connection
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("PCA chính là chọn k vector riêng có trị riêng λ lớn nhất!", 27, GOLD))
        st6 = para("Giữ lại các hướng trị riêng lớn giúp nén dữ liệu nhiều chiều mà giữ lại tối đa phương sai!", 22, GOLD, y=-2.2)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Centering predictors x - x_bar breaks correlation!
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Mẹo thực hành: Chuẩn hóa (x − x̄)/s để làm tròn elip!", 28, GREEN))
        st7 = para("Khi đưa biến đầu vào về trung bình 0 và SD 1, elip hậu nghiệm tròn lại — HMC chạy nhanh gấp 10 lần!", 21, GREEN, y=-2.2)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -4.8, 0])
        form = para("Σ·vᵢ = λᵢ·vᵢ   |   Độ dài trục elip = 2·√λᵢ\nChuẩn hóa dữ liệu trước khi chạy MCMC để tránh thung lũng dẹt!", 22, GOLD, y=-4.8)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
