import json, math, os
import numpy as np
from common import *


class RocVsCalibrationThreshold(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 06 · BÀI 6.3",
            "Đánh giá GLM: AUC–ROC Tốt chưa chắc Đủ!\nHiệu chỉnh Xác suất & Ngưỡng Quyết định",
            "Phân biệt thứ hạng (ROC) vs Độ thật thà xác suất (Calibration)",
            hold=2.0,
        )

        mark("s1")
        c = cap("1. Biểu đồ Calibration: Mô hình đoán 70% phải đúng khoảng 70%!", 21, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        ax = Axes(x_range=[0, 1, 0.2], y_range=[0, 1, 0.2], x_length=5.0, y_length=5.0,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = Text("Xác suất mô hình dự đoán", font=FONT, font_size=15, color=DIM).next_to(ax, DOWN, buff=0.14)
        yl = Text("Tỷ lệ thật", font=FONT, font_size=15, color=DIM).next_to(ax, LEFT, buff=0.14)
        perf = DashedLine(ax.c2p(0, 0), ax.c2p(1, 1), color=GREEN, stroke_width=3)

        # Overconfident S-curve (high AUC, poor calibration!) vs well-calibrated curve
        xs = np.linspace(0.05, 0.95, 40)
        bad_cal = VMobject(color=RED, stroke_width=4).set_points_smoothly([ax.c2p(x, 0.5 + 0.35 * math.tanh(2.5 * (x - 0.5))) for x in xs])
        good_cal = VMobject(color=BLUE, stroke_width=4).set_points_smoothly([ax.c2p(x, x + 0.03 * math.sin(2 * math.pi * x)) for x in xs])

        st = para("Đường ĐỎ vẫn xếp hạng đúng (AUC = 0.90) nhưng TỰ TIN THÁI QUÁ:\nđoán 90% mà thực tế chỉ đúng 78%! Đường XANH bám sát đường chéo chuẩn!", 19, RED, y=-2.85, w=7.6)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), Create(perf), run_time=1.2)
        self.play(Create(bad_cal), FadeIn(st), run_time=2.0)
        self.wait(1.6)
        self.play(Create(good_cal), run_time=1.8)
        self.wait(1.6)

        # Act 2: Threshold 0.50 vs Cost-sensitive 0.20 in medicine!
        mark("s2")
        c = swap_cap(self, c, cap("2. Đừng mặc định ngưỡng 0.50! Đặt ngưỡng theo Chi phí sai lầm", 21, BLUE))
        box = RoundedRectangle(width=7.8, height=2.0, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -4.8, 0])
        form = para("Sàng lọc bệnh nặng: Bỏ sót ca bệnh mất 100đ, báo nhầm mất 10đ\n⇒ Hạ ngưỡng xuống p* = 10/(10+100) ≈ 0.09 thay vì 0.50!\nĐo độ hiệu chỉnh bằng Brier Score = (1/N) ∑ (pᵢ − yᵢ)².", 18, GOLD, y=-4.8, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        self.wait(2.6)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
