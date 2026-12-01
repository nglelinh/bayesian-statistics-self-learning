import json, os
import numpy as np
from common import *

class ResidualDiagnostics(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.20 (VIDEO 1/2)", "Kiểm tra Giả định Mô hình:\nChẩn đoán Phần dư & Phát hiện Ngoại lai")
        c = cap("Biểu đồ Phần dư (Residuals): Tấm gương soi lỗi mô hình", 28, GOLD)
        self.add(c)

        # S1: Healthy white-noise residuals around 0
        t0 = start_vo("s1")
        axes = Axes(x_range=[0, 10, 2], y_range=[-3, 3, 1], x_length=7.4, y_length=4.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.2, 0])
        zero_l = DashedLine(axes.c2p(0, 0), axes.c2p(10, 0), color=GOLD, stroke_width=3)
        rng = np.random.default_rng(20)
        xs = np.linspace(0.5, 9.5, 36)
        r_good = np.clip(rng.normal(0, 0.7, 36), -2.5, 2.5)
        dots = VGroup(*[Dot(axes.c2p(x, y), radius=0.075, color=GREEN) for x, y in zip(xs, r_good)])
        st = para("Phần dư đẹp: Các chấm xanh phân tán ngẫu nhiên đều quanh đường 0, không có hình thù!", 21, GREEN, y=-1.6, w=7.6)
        self.play(Create(axes), Create(zero_l), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.02), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: U-shaped residual -> Missed nonlinearity!
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Phần dư cong hình chữ U → Bỏ sót quan hệ phi tuyến!", 28, RED))
        r_u = np.clip(0.11 * (xs - 5.0)**2 - 1.2 + rng.normal(0, 0.25, 36), -2.6, 2.6)
        dots_u = VGroup(*[Dot(axes.c2p(x, y), radius=0.075, color=RED) for x, y in zip(xs, r_u)])
        st2 = para("Thấy rõ hình chữ U: Mô hình tuyến tính đang thiếu số hạng bậc hai x² hoặc hàm phi tuyến!", 21, RED, y=-1.6, w=7.6)
        self.play(Transform(dots, dots_u), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: Funnel / Fan-shaped residual -> Heteroscedasticity!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Phần dư loe hình cái phễu → Phương sai thay đổi!", 28, GOLD))
        r_fan = np.clip(rng.normal(0, 0.1 + 0.14 * xs), -2.7, 2.7)
        dots_f = VGroup(*[Dot(axes.c2p(x, y), radius=0.075, color=GOLD) for x, y in zip(xs, r_fan)])
        st3 = para("Càng sang phải độ phân tán càng phình to → vi phạm giả định phương sai đồng nhất (σ cố định)!", 21, GOLD, y=-1.6, w=7.6)
        self.play(Transform(dots, dots_f), ReplacementTransform(st, st3), run_time=2.5)
        st = st3
        end_vo("s3", t0)

        # S4: Wave / Autocorrelated residual -> Violated Independence!
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Phần dư lượn sóng theo thời gian → Vi phạm tính Độc lập!", 27, BLUE))
        r_wave = np.clip(1.4 * np.sin(xs * 0.9) + rng.normal(0, 0.2, 36), -2.6, 2.6)
        dots_w = VGroup(*[Dot(axes.c2p(x, y), radius=0.075, color=BLUE) for x, y in zip(xs, r_wave)])
        st4 = para("Điểm sau nối đuôi điểm trước (tự tương quan) → cần mô hình chuỗi thời gian AR hoặc GP!", 21, BLUE, y=-1.6, w=7.6)
        self.play(Transform(dots, dots_w), ReplacementTransform(st, st4), run_time=2.5)
        st = st4
        end_vo("s4", t0)

        # S5: Outlier vs High-leverage point
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Phân biệt Ngoại lai (y lạ) vs Điểm đòn bẩy (x lạ)", 28, RED))
        st5 = para("Điểm đòn bẩy có x rất xa tâm mới là thứ bẻ gãy độ dốc hồi quy mạnh nhất — cần kiểm tra kỹ!", 21, RED, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=1.8)
        st = st5
        end_vo("s5", t0)

        # S6: Turning diagnosis into concrete model fixes
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Chuyển chẩn đoán thành nâng cấp mô hình Bayes cụ thể!", 27, GREEN))
        box_f = RoundedRectangle(width=7.6, height=1.6, corner_radius=0.2, color=GREEN, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.3, 0])
        f_txt = para("• Chữ U → thêm x² hoặc spline/GP   • Ngoại lai → đổi sang Student-t\n• Hình phễu → mô hình hóa log(σᵢ) = γ₀ + γ₁xᵢ!", 21, WHITE, y=-3.3, w=7.1)
        self.play(FadeIn(box_f), FadeIn(f_txt), run_time=2.0)
        end_vo("s6", t0)

        # S7: Q-Q plot for checking tail normality
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Biểu đồ Q-Q Plot: Soi độ dày hai đuôi của phần dư", 28, GOLD))
        st7 = para("Nếu hai đầu Q-Q cong vểnh khỏi đường chéo 45°, phần dư có đuôi nặng — hãy dùng likelihood t!", 21, GOLD, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing summary
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.4, 0])
        form = para("Phần dư đẹp = Nhiễu trắng đều quanh 0!\nMọi hoa văn còn sót lại trong phần dư đều là tín hiệu mô hình đã bỏ lỡ.", 21, GOLD, y=-5.4, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
