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

        # S1: 10,000 people grid
        t0 = start_vo("s1")
        pop_box = RoundedRectangle(width=7.6, height=2.0, corner_radius=0.2, color=BLUE, fill_color=CELL, fill_opacity=0.9).move_to([0, 2.8, 0])
        pop_txt = para("Quần thể 10.000 người  (Tỷ lệ bệnh thật = 1%)", 26, WHITE, y=2.8)
        st = para("Đừng tính ngay bằng công thức — hãy chia 10.000 người thành 2 nhóm!", 23, GOLD, y=1.1)
        self.play(FadeIn(pop_box), FadeIn(pop_txt), FadeIn(st), run_time=1.8)
        end_vo("s1", t0)

        # S2: Split into 100 sick vs 9900 healthy
        t0 = start_vo("s2")
        sick_box = RoundedRectangle(width=3.4, height=1.5, corner_radius=0.18, color=RED, fill_color=CELL, fill_opacity=0.92).move_to([-2.0, -0.3, 0])
        heal_box = RoundedRectangle(width=3.6, height=1.5, corner_radius=0.18, color=GREEN, fill_color=CELL, fill_opacity=0.92).move_to([2.0, -0.3, 0])
        sick_txt = para("Có bệnh (D+)\n100 người", 23, RED, y=-0.3)
        heal_txt = para("Không bệnh (D−)\n9.900 người", 23, GREEN, y=-0.3)
        arr1 = Arrow(pop_box.get_bottom() + LEFT * 1.0, sick_box.get_top(), buff=0.1, color=RED)
        arr2 = Arrow(pop_box.get_bottom() + RIGHT * 1.0, heal_box.get_top(), buff=0.1, color=GREEN)
        st2 = para("1% của 10.000 = 100 người bệnh; 9.900 người còn lại khỏe mạnh", 23, WHITE, y=-1.6)
        self.play(Create(arr1), Create(arr2), FadeIn(sick_box), FadeIn(heal_box), FadeIn(sick_txt), FadeIn(heal_txt), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: Test accuracy -> 95 TP and 495 FP
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Độ nhạy 95% & Dương tính giả 5%", 32, BLUE))
        tp_box = RoundedRectangle(width=3.4, height=1.5, corner_radius=0.18, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([-2.0, -3.1, 0])
        fp_box = RoundedRectangle(width=3.6, height=1.5, corner_radius=0.18, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([2.0, -3.1, 0])
        tp_txt = para("Dương tính thật\n95 người (95%)", 22, GOLD, y=-3.1)
        fp_txt = para("Dương tính giả\n495 người (5%)", 22, GOLD, y=-3.1)
        arr3 = Arrow(sick_box.get_bottom(), tp_box.get_top(), buff=0.1, color=GOLD)
        arr4 = Arrow(heal_box.get_bottom(), fp_box.get_top(), buff=0.1, color=GOLD)
        st3 = para("95% × 100 = 95 ca thật  |  5% × 9.900 = 495 ca dương tính giả!", 23, GOLD, y=-4.3)
        self.play(Create(arr3), Create(arr4), FadeIn(tp_box), FadeIn(fp_box), FadeIn(tp_txt), FadeIn(fp_txt), ReplacementTransform(st, st3), run_time=2.8)
        st = st3
        end_vo("s3", t0)

        # S4: Conditioning on T+ (95 + 495 = 590)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Thu hẹp không gian mẫu vào nhóm T+", 32, RED))
        self.play(
            tp_box.animate.set_stroke(RED, width=5),
            fp_box.animate.set_stroke(RED, width=5),
            heal_box.animate.set_opacity(0.35),
            run_time=1.5
        )
        p_tr = ValueTracker(0.0)
        bar = always_redraw(lambda: RoundedRectangle(
            width=max(0.2, 7.2 * p_tr.get_value()), height=0.45, corner_radius=0.1, color=RED, fill_color=RED, fill_opacity=0.75
        ).move_to([-3.6 + 3.6 * p_tr.get_value(), -5.0, 0]))
        st4 = para("Tổng dương tính = 95 + 495 = 590 người → P(D+|T+) = 95 / 590 ≈ 16.1%!", 23, RED, y=-5.7)
        self.play(FadeIn(bar), ReplacementTransform(st, st4), p_tr.animate.set_value(95/590), run_time=3.0)
        st = st4
        end_vo("s4", t0)

        # S5: Confusion between P(T+|D+) and P(D+|T+)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Bẫy kinh điển: P(T+|D+) ≠ P(D+|T+)", 32, BLUE))
        st5 = para("Xét nghiệm đúng 95% (T+|D+) nhưng khi dương tính chỉ 16.1% mắc bệnh (D+|T+)!", 22, BLUE, y=-5.7)
        self.play(ReplacementTransform(st, st5), run_time=1.8)
        st = st5
        end_vo("s5", t0)


        # S7: Second test updates posterior sequentially!
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Xét nghiệm lần 2: Hậu nghiệm hôm nay là Tiên nghiệm ngày mai", 28, GREEN))
        st7 = para("Lấy hậu nghiệm 16.1% làm tiên nghiệm mới: nếu xét nghiệm lần 2 vẫn dương tính,\nxác suất mắc bệnh nhảy vọt lên gần 78.4%!", 22, GREEN, y=-5.7)
        self.play(ReplacementTransform(st, st7), run_time=2.0)
        st = st7
        end_vo("s7", t0)

        # S8: Base rate neglect warning
        t0 = start_vo("s8")
        c = swap_cap(self, c, cap("Cảnh báo sai lầm bỏ qua Tỷ lệ nền (Base Rate Fallacy)", 28, RED))
        st8 = para("Luôn kiểm tra tỷ lệ nền P(D+) trước khi kết luận từ một kết quả dương tính đơn lẻ!", 22, RED, y=-5.7)
        self.play(ReplacementTransform(st, st8), run_time=1.8)
        st = st8
        end_vo("s8", t0)

        # S6: Bayes formula lock-in
        t0 = start_vo("s6")
        self.play(FadeOut(bar), run_time=0.5)
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.3, 0])
        form = para("P(D+ | T+) = P(T+ | D+) · P(D+) / P(T+) = 95 / 590 ≈ 16.1%", 23, GOLD, y=-5.3)
        self.play(FadeIn(box), FadeIn(form), ReplacementTransform(st, VGroup()), run_time=1.2)
        end_vo("s6", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
