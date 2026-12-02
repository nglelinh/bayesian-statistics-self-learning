import json, math, os
import numpy as np
from common import *


class BdlAleatoricEpistemic(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 07 · BÀI 7.4 (HỌC SÂU BAYES)",
            "Bất định Aleatoric vs Epistemic:\nBiết Khi Nào Mạng Nơ-ron Đang 'Đoán Mò'!",
            "Trong vùng đã học (ID) vs Vùng lạ ngoài phân phối (OOD)",
            hold=2.0,
        )

        mark("s1")
        c = cap("Bí quyết của Học sâu Bayes (Deep Ensembles / MC Dropout)", 23, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        ax = Axes(x_range=[-4, 4, 1], y_range=[-3, 4, 1], x_length=7.4, y_length=4.8,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        rng = np.random.default_rng(704)
        xs_id = np.linspace(-2.0, 2.0, 18)
        ys_id = np.sin(xs_id) + rng.normal(0, 0.25, size=len(xs_id))
        dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.08, color=WHITE) for x, y in zip(xs_id, ys_id)])

        # 5 ensemble curves: agree tightly on [-2, 2], fan out wildly on [-4, -2] and [2, 4]!
        xs_all = np.linspace(-3.8, 3.8, 100)
        ens = VGroup()
        slopes = [-0.6, -0.25, 0.05, 0.35, 0.7]
        for sl in slopes:
            pts = [ax.c2p(x, max(-2.8, min(3.8, math.sin(x) + (sl * (abs(x) - 2.0) ** 1.6 if abs(x) > 2.0 else 0.0)))) for x in xs_all]
            ens.add(VMobject(color=BLUE, stroke_width=2.5, stroke_opacity=0.65).set_points_smoothly(pts))

        id_box = DashedVMobject(Rectangle(width=3.7, height=4.4, color=GREEN, stroke_width=2).move_to(ax.c2p(0, 0.5)), num_dashes=28)
        id_lbl = Text("Vùng đã học (ID)", font=FONT, font_size=16, color=GREEN).move_to(ax.c2p(0, 3.3))
        ood_lbl = Text("Ngoài phân phối (OOD!)", font=FONT, font_size=16, color=RED).move_to(ax.c2p(2.95, 3.3))

        st = para("• Trong vùng đã học (Xanh): 5 mô hình ĐỒNG THUẬN cao → chỉ còn nhiễu dữ liệu (Aleatoric).\n• Vùng lạ OOD (Đỏ): 5 mô hình TÁCH RẼ DỮ DỘI → Bất định mô hình (Epistemic) vọt cao!", 18, WHITE, y=-2.8, w=7.6)

        self.play(Create(ax), FadeIn(dots), Create(id_box), FadeIn(id_lbl), FadeIn(ood_lbl), run_time=1.6)
        self.play(LaggedStart(*[Create(e) for e in ens], lag_ratio=0.2), FadeIn(st), run_time=3.2)
        self.wait(2.0)

        box = RoundedRectangle(width=7.8, height=1.45, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -4.95, 0])
        form = para("Tổng phương sai = Aleatoric (nhiễu sẵn có) + Epistemic (thiếu dữ liệu)\nXe tự lái & AI y khoa dùng Epistemic cao để tự động chuyển quyền cho con người!", 18, GOLD, y=-4.95, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
