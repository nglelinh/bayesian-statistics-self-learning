import json, os
from scipy import stats
from common import *

class GammaPositiveRate(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 3.2) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Phân phối Gamma: Miền dương (0, ∞) & Cặp liên hợp", 30, GOLD)
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 0.85, 0.2], x_length=7.4, y_length=4.5,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        self.add(c)

        # S1: Why Gamma? Positive parameters lambda > 0
        t0 = start_vo("s1")
        curve = axes.plot(lambda x: stats.gamma.pdf(x, a=1.0, scale=1.0), x_range=[0.05, 9.8], color=BLUE, stroke_width=4.5)
        st = para("Khi tham số dương λ > 0 (tốc độ, độ chính xác), Gamma(1, 1) chính là Exponential(1)!", 22, WHITE, y=-2.0)
        self.play(Create(axes), Create(curve), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Increase shape alpha -> shifts right & peaks
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Tăng shape α (với rate β = 1): đỉnh dịch sang phải", 30, GREEN))
        c_a3 = axes.plot(lambda x: stats.gamma.pdf(x, a=3.0, scale=1.0), x_range=[0.05, 9.8], color=GREEN, stroke_width=4.5)
        st2 = para("Gamma(α = 3, β = 1): kỳ vọng E[λ] = α/β = 3.0; không chạm 0 nữa mà thành chuông lệch!", 22, GREEN, y=-2.0)
        self.play(Transform(curve, c_a3), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: Increase rate beta -> compresses toward 0 and sharpens
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Tăng rate β (cỡ mẫu thời gian): nén chặt hơn!", 30, RED))
        c_b2 = axes.plot(lambda x: min(0.84, stats.gamma.pdf(x, a=6.0, scale=0.5)), x_range=[0.05, 9.8], color=RED, stroke_width=4.5)
        st3 = para("Gamma(α = 6, β = 2): kỳ vọng vẫn 6/2 = 3.0, nhưng phương sai α/β² giảm còn một nửa!", 22, RED, y=-2.0)
        self.play(Transform(curve, c_b2), ReplacementTransform(st, st3), run_time=2.5)
        st = st3
        end_vo("s3", t0)

        # S4: Gamma function generalizes factorial
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Hàm Gamma Γ(α) mở rộng giai thừa sang số thực", 30, GOLD))
        box_g = RoundedRectangle(width=7.6, height=1.6, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.5, 0])
        g_txt = para("Với số nguyên: Γ(n) = (n − 1)!   |   Với số thực: Γ(0.5) = √π ≈ 1.772\nGiúp chuẩn hóa mọi mật độ Gamma(α, β) bất kể α không nguyên!", 22, WHITE, y=-3.5)
        self.play(FadeIn(box_g), FadeIn(g_txt), run_time=2.0)
        end_vo("s4", t0)

        # S5: Gamma-Poisson conjugate update
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Cập nhật Gamma–Poisson: Cộng sự kiện & thời gian", 29, BLUE))
        c_post = axes.plot(lambda x: min(0.84, stats.gamma.pdf(x, a=18.0, scale=1/5.0)), x_range=[0.05, 9.8], color=GOLD, stroke_width=5)
        st4 = para("Thêm 12 sự kiện trong 3 giờ → Gamma(6 + 12, 2 + 3) = Gamma(18, 5) với tâm 3.6!", 22, GOLD, y=-2.0)
        self.play(Transform(curve, c_post), ReplacementTransform(st, st4), run_time=2.5)
        st = st4
        end_vo("s5", t0)


        # S7: Gamma(alpha, beta) for precision tau = 1/sigma^2
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Ứng dụng thứ hai: Prior cho độ chính xác τ = 1/σ²", 29, GREEN))
        st7 = para("Ngoài tốc độ Poisson, Gamma còn là prior liên hợp chuẩn cho độ chính xác của phân phối Chuẩn!", 22, GREEN, y=-2.0)
        self.play(ReplacementTransform(st, st7), run_time=2.0)
        st = st7
        end_vo("s7", t0)

        # S8: Shape-Scale vs Shape-Rate parametrization warning
        t0 = start_vo("s8")
        c = swap_cap(self, c, cap("Cẩn thận ký hiệu: Rate β hay Scale θ = 1/β?", 30, RED))
        st8 = para("SciPy dùng scale = 1/β, còn PyMC/Stan thường dùng rate β — luôn kiểm tra tài liệu trước khi gọi hàm!", 22, RED, y=-2.0)
        self.play(ReplacementTransform(st, st8), run_time=1.8)
        st = st8
        end_vo("s8", t0)

        # S6: Closing summary
        t0 = start_vo("s6")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.5, 0])
        form = para("Gamma(α, β): E[λ] = α/β   |   Var(λ) = α/β²\nα đếm tổng sự kiện ảo+thật; β đếm tổng thời gian quan sát!", 22, GOLD, y=-5.5)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s6", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
