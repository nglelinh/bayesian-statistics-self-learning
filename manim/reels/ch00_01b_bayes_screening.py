import json, os
from common import *

class BayesScreening2x2(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 1.8) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Xác suất có điều kiện & Xét nghiệm 10.000 người", 31, GOLD)
        self.add(c)

        # S1: 10x10 dot grid (1 dot = 100 people, 100 dots = 10,000 people)
        t0 = start_vo("s1")
        dots = VGroup()
        for r in range(10):
            for col in range(10):
                d = Dot([(-2.25 + col * 0.5), (3.8 - r * 0.42), 0], radius=0.13, color=BLUE)
                dots.add(d)
        grid_lbl = para("100 chấm = 10.000 người (mỗi chấm đại diện 100 người)", 22, DIM, y=4.45)
        st = para("Đừng tính ngay bằng công thức — hãy nhìn trực tiếp 10.000 người qua lưới 100 chấm!", 22, GOLD, y=-0.65)
        self.play(FadeIn(grid_lbl), LaggedStart(*[FadeIn(d, scale=0.6) for d in dots], lag_ratio=0.015), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Split into 1 sick dot (RED = 100) vs 99 healthy dots (GREEN = 9,900) + side-by-side boxes
        t0 = start_vo("s2")
        sick_box = RoundedRectangle(width=3.5, height=1.35, corner_radius=0.18, color=RED, fill_color=CELL, fill_opacity=0.92).move_to([-2.0, -1.75, 0])
        heal_box = RoundedRectangle(width=3.5, height=1.35, corner_radius=0.18, color=GREEN, fill_color=CELL, fill_opacity=0.92).move_to([2.0, -1.75, 0])
        sick_txt = para("Có bệnh (D+)\n1 chấm = 100 người", 21, RED, x=-2.0, y=-1.75, w=3.1)
        heal_txt = para("Không bệnh (D−)\n99 chấm = 9.900 người", 21, GREEN, x=2.0, y=-1.75, w=3.1)
        st2 = para("Tỷ lệ bệnh 1%: chỉ có ĐÚNG 1 chấm đỏ mắc bệnh và 99 chấm xanh khỏe mạnh!", 22, WHITE, y=-0.65)
        self.play(
            dots[0].animate.set_color(RED).scale(1.25),
            *[dots[i].animate.set_color(GREEN) for i in range(1, 100)],
            FadeIn(sick_box), FadeIn(heal_box), FadeIn(sick_txt), FadeIn(heal_txt),
            ReplacementTransform(st, st2),
            run_time=2.5
        )
        st = st2
        end_vo("s2", t0)

        # S3: Test accuracy -> 1 red dot positive (95 TP) and 5 green dots false positive (495 FP)
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Độ nhạy 95% & Dương tính giả 5%", 32, BLUE))
        fp_indices = [1, 2, 3, 4, 5]
        tp_box = RoundedRectangle(width=3.5, height=1.35, corner_radius=0.18, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([-2.0, -3.55, 0])
        fp_box = RoundedRectangle(width=3.5, height=1.35, corner_radius=0.18, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([2.0, -3.55, 0])
        tp_txt = para("Dương tính thật\n95 người (95%)", 21, GOLD, x=-2.0, y=-3.55, w=3.1)
        fp_txt = para("Dương tính giả\n495 người (~5 chấm)", 21, GOLD, x=2.0, y=-3.55, w=3.1)
        arr3 = Arrow(sick_box.get_bottom(), tp_box.get_top(), buff=0.08, color=GOLD)
        arr4 = Arrow(heal_box.get_bottom(), fp_box.get_top(), buff=0.08, color=GOLD)
        st3 = para("5% của 99 chấm xanh cho tới 5 chấm vàng dương tính giả — gấp 5 lần chấm bệnh thật!", 22, GOLD, y=-0.65)
        self.play(
            *[dots[i].animate.set_color(GOLD).scale(1.2) for i in fp_indices],
            Create(arr3), Create(arr4), FadeIn(tp_box), FadeIn(fp_box), FadeIn(tp_txt), FadeIn(fp_txt),
            ReplacementTransform(st, st3),
            run_time=2.8
        )
        st = st3
        end_vo("s3", t0)

        # S4: Dim all negative dots -> only 1 RED + 5 GOLD remain bright!
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Thu hẹp vào nhóm Dương tính: Chỉ 1 Đỏ trên 6 Chấm!", 30, RED))
        st4 = para("95 / (95 + 495) = 95 / 590 ≈ 16.1% — chỉ 1 trong ~6 chấm dương tính thực sự mắc bệnh!", 22, RED, y=-0.65)
        self.play(
            *[dots[i].animate.set_opacity(0.15) for i in range(6, 100)],
            tp_box.animate.set_stroke(RED, width=5),
            fp_box.animate.set_stroke(RED, width=5),
            ReplacementTransform(st, st4),
            run_time=2.5
        )
        st = st4
        end_vo("s4", t0)

        # S5: Confusion between P(T+|D+) and P(D+|T+)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Bẫy kinh điển: P(T+|D+) ≠ P(D+|T+)", 32, BLUE))
        st5 = para("Xét nghiệm đúng 95% (T+|D+) nhưng khi dương tính chỉ 16.1% mắc bệnh (D+|T+)!", 22, BLUE, y=-0.65)
        self.play(ReplacementTransform(st, st5), run_time=1.8)
        st = st5
        end_vo("s5", t0)

        # S7: Second test updates posterior sequentially!
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Xét nghiệm lần 2: Hậu nghiệm hôm nay là Tiên nghiệm ngày mai", 28, GREEN))
        st7 = para("Lấy hậu nghiệm 16.1% làm tiên nghiệm mới: nếu xét nghiệm lần 2 vẫn dương tính,\nxác suất mắc bệnh nhảy vọt lên gần 78.4%!", 21, GREEN, y=-0.65)
        self.play(ReplacementTransform(st, st7), run_time=2.0)
        st = st7
        end_vo("s7", t0)

        # S8: Base rate neglect warning
        t0 = start_vo("s8")
        c = swap_cap(self, c, cap("Cảnh báo sai lầm bỏ qua Tỷ lệ nền (Base Rate Fallacy)", 28, RED))
        st8 = para("Luôn kiểm tra tỷ lệ nền P(D+) trước khi kết luận từ một kết quả dương tính đơn lẻ!", 22, RED, y=-0.65)
        self.play(ReplacementTransform(st, st8), run_time=1.8)
        st = st8
        end_vo("s8", t0)

        # S6: Bayes formula lock-in
        t0 = start_vo("s6")
        box = RoundedRectangle(width=7.8, height=1.35, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.3, 0])
        form = para("P(D+ | T+) = P(T+ | D+) · P(D+) / P(T+) = 95 / 590 ≈ 16.1%", 23, GOLD, y=-5.3)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s6", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
