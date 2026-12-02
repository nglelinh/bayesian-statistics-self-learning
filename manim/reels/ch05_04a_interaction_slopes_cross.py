import json, math, os
from common import *


class InteractionSlopesCross(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 05 · BÀI 5.4",
            "Hiệu ứng Tương tác (Interaction):\nTừ Song song đến Cắt chéo!",
            "Khi tác động của Nước (X₁) phụ thuộc vào Ánh sáng (X₂)",
            hold=2.0,
        )

        mark("s1")
        c = cap("Kéo hệ số tương tác β₃ từ 0.0 (Song song) → +1.8 (Tương tác mạnh)!", 21, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        b3_tr = ValueTracker(0.0)
        ax = Axes(x_range=[0, 4, 1], y_range=[0, 10, 2], x_length=7.4, y_length=5.0,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = Text("Lượng nước tưới (X₁)", font=FONT, font_size=16, color=DIM).next_to(ax, DOWN, buff=0.14)

        def dyn_lines():
            b3 = b3_tr.get_value()
            # Group 0 (Bóng râm: Z = 0): slope = 0.6
            # Group 1 (Đủ nắng: Z = 1): slope = 0.6 + b3
            l0 = Line(ax.c2p(0, 2.0), ax.c2p(4, 2.0 + 0.6 * 4), color=BLUE, stroke_width=4.5)
            l1 = Line(ax.c2p(0, 2.6), ax.c2p(4, min(9.8, 2.6 + (0.6 + b3) * 4)), color=GOLD, stroke_width=4.5)
            t0 = Text("Bóng râm (Z=0)", font=FONT, font_size=16, color=BLUE).next_to(l0.get_end(), LEFT, buff=0.1).shift(DOWN * 0.25)
            t1 = Text("Đủ nắng (Z=1)", font=FONT, font_size=16, color=GOLD).next_to(l1.get_end(), LEFT, buff=0.1).shift(UP * 0.25)
            return VGroup(l0, l1, t0, t1)

        def dyn_txt():
            b3 = b3_tr.get_value()
            if b3 < 0.2:
                msg = "Mô hình CỘNG (β₃ = 0): Hai đường SONG SONG!\nTưới nước giúp ích như nhau dù nắng hay râm."
                col = BLUE
            else:
                msg = f"Mô hình TƯƠNG TÁC (β₃ = +{b3:.1f}): Độ dốc TÁCH RỜI!\nTưới nước chỉ làm cây lớn vọt KHI CÓ ĐỦ ÁNH SÁNG!"
                col = GOLD
            return para(msg, 19, col, y=-3.0, w=7.6)

        live_l = always_redraw(dyn_lines)
        live_t = always_redraw(dyn_txt)

        self.play(Create(ax), FadeIn(xl), FadeIn(live_l), FadeIn(live_t), run_time=1.3)
        self.wait(1.4)
        self.play(b3_tr.animate.set_value(1.3), run_time=4.2, rate_func=smooth)
        self.wait(1.8)

        box = RoundedRectangle(width=7.8, height=1.45, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("y ~ α + β₁·X₁ + β₂·Z + β₃·(X₁·Z)   ⇒   Độ dốc theo X₁ = β₁ + β₃·Z\nLuôn chuẩn hóa (centering) biến liên tục trước khi nhân tương tác!", 18, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
