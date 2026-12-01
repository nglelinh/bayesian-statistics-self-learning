import json, math, os
import numpy as np
from common import *


def two_sided_z_p(heads, n):
    z = abs(heads - 0.5 * n) / math.sqrt(0.25 * n)
    return math.erfc(z / math.sqrt(2.0))


class OptionalStoppingTrap(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 01 · BÀI 1.1 (VIDEO 2/2)",
            "Bẫy Dừng Thu thập Tùy ý:\nNhìn dữ liệu đến khi p < 0.05!",
            "Optional Stopping làm phồng Dương tính giả ra sao?",
            hold=2.0,
        )

        mark("s1")
        c = cap("Đồng xu 100% CÔNG BẰNG (p = 0.5) — Nhưng ta cứ 'ngó' p-value!", 24, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        # Find a real fair-coin seed that crosses p < 0.05 somewhere between n=30 and n=160!
        chosen_ps = None
        for seed in range(1, 300):
            rng = np.random.default_rng(seed)
            flips = rng.binomial(1, 0.5, size=180)
            ps = [two_sided_z_p(int(np.sum(flips[:n])), n) for n in range(10, 181, 2)]
            if min(ps) < 0.035 and ps[0] > 0.35 and ps[-1] > 0.25:
                chosen_ps = ps
                break
        ns = list(range(10, 181, 2))
        hit_i = next(i for i, pv in enumerate(chosen_ps) if pv < 0.05)

        ax = Axes(x_range=[0, 185, 30], y_range=[0, 1.05, 0.2], x_length=7.4, y_length=5.2,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        xl = VGroup(*[Text(str(x), font=FONT, font_size=16, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.14) for x in range(0, 181, 30)])
        yl = VGroup(*[Text(f"{y:.1f}", font=FONT, font_size=15, color=DIM).next_to(ax.c2p(0, y), LEFT, buff=0.1) for y in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]])
        alpha_line = DashedLine(ax.c2p(0, 0.05), ax.c2p(185, 0.05), color=RED, stroke_width=3)
        alpha_lbl = Text("α = 0.05", font=FONT, font_size=17, color=RED).next_to(alpha_line, UP, buff=0.06).shift(RIGHT * 2.5)
        st = para("Tung đồng xu cân (H₀ ĐÚNG 100%) và tính lại p-value sau mỗi 2 lần tung...", 20, WHITE, y=-2.9, w=7.6)

        self.play(Create(ax), FadeIn(xl), FadeIn(yl), Create(alpha_line), FadeIn(alpha_lbl), FadeIn(st), run_time=1.2)

        # Animate p-value trajectory live up to the false-positive crossing!
        pts_pre = [ax.c2p(ns[i], chosen_ps[i]) for i in range(hit_i + 1)]
        path_pre = VMobject(color=BLUE, stroke_width=4).set_points_as_corners(pts_pre)
        dot_hit = Dot(pts_pre[-1], radius=0.14, color=RED)
        st2 = para(f"Tại n = {ns[hit_i]}: p = {chosen_ps[hit_i]:.3f} < 0.05!\nNhà nghiên cứu vội DỪNG LẠI và công bố: 'Đồng xu bị lệch (có ý nghĩa thống kê)!'", 20, RED, y=-2.9, w=7.6)
        self.play(Create(path_pre), run_time=4.5, rate_func=linear)
        self.play(FadeIn(dot_hit, scale=1.8), ReplacementTransform(st, st2), run_time=1.0)
        st = st2
        self.wait(1.8)

        # Continue plotting to show it bounces right back above 0.05!
        mark("s2")
        pts_post = [ax.c2p(ns[i], chosen_ps[i]) for i in range(hit_i, len(ns))]
        path_post = VMobject(color=DIM, stroke_width=3.5).set_points_as_corners(pts_post)
        st3 = para("Nếu tung tiếp tới n = 180, p-value lập tức vọt ngược lên > 0.25!\nĐó chỉ là dao động ngẫu nhiên — nhưng luật dừng tùy ý đã biến nó thành bài báo SAI!", 20, GOLD, y=-2.9, w=7.6)
        self.play(Create(path_post), ReplacementTransform(st, st3), run_time=3.5, rate_func=linear)
        st = st3
        self.wait(1.6)

        # Scene 3: Bar comparison of False Positive Rate: 5% vs ~28%!
        mark("s3")
        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.0, 0])
        form = para("Kiểm tra 1 lần cố định: Dương tính giả = 5%\nNgó p-value liên tục rồi dừng ngay khi p < 0.05: Dương tính giả vọt lên > 25%!", 20, GOLD, y=-5.0, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
