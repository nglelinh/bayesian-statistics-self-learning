import json, os
from common import *

class SampleSpaceKolmogorov(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 1.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Không gian mẫu & Tiên đề Kolmogorov", 34, GOLD)
        self.add(c)

        # S1: Sample space box & 6 die outcomes
        t0 = start_vo("s1")
        omega_box = RoundedRectangle(width=7.6, height=4.4, corner_radius=0.25, color=DIM, fill_color=CELL, fill_opacity=0.8).move_to([0, 1.3, 0])
        omega_lbl = para("Ω = {1, 2, 3, 4, 5, 6}", 28, GOLD, y=3.1)
        dice = VGroup()
        for idx, k in enumerate(range(1, 7)):
            col_i, row_i = idx % 3, idx // 3
            sq = RoundedRectangle(width=1.6, height=1.2, corner_radius=0.15, color=BLUE, fill_color="#1b263b", fill_opacity=0.95)
            sq.move_to([-2.1 + col_i * 2.1, 1.8 - row_i * 1.5, 0])
            tx = Text(str(k), font=FONT, font_size=34, color=WHITE).move_to(sq.get_center())
            dice.add(VGroup(sq, tx))
        st = para("Mỗi kết quả sơ cấp chiếm đúng 1/6 không gian mẫu Ω", 24, WHITE, y=-1.6)
        self.play(FadeIn(omega_box), FadeIn(omega_lbl), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(d, scale=0.8) for d in dice], lag_ratio=0.25), FadeIn(st), run_time=3.5)
        end_vo("s1", t0)

        # S2: Highlight Event A = {2, 4, 6} and Event B = {4, 5, 6}
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Biến cố A (chẵn) & Biến cố B (≥ 4)", 32, BLUE))
        st2 = para("Biến cố A = {2, 4, 6} → P(A) = 3/6 = 0.50", 24, BLUE, y=-1.6)
        self.play(
            *[dice[i][0].animate.set_fill(BLUE, opacity=0.45).set_stroke(BLUE, width=4) for i in (1, 3, 5)],
            ReplacementTransform(st, st2),
            run_time=2.5
        )
        st = st2
        self.wait(1.5)
        st3 = para("Biến cố B = {4, 5, 6} → phần tử 4 và 6 nằm ở cả A lẫn B!", 23, GOLD, y=-1.6)
        self.play(
            dice[4][0].animate.set_fill(GOLD, opacity=0.45).set_stroke(GOLD, width=4),
            dice[3][0].animate.set_stroke(GOLD, width=6),
            dice[5][0].animate.set_stroke(GOLD, width=6),
            ReplacementTransform(st, st3),
            run_time=2.5
        )
        st = st3
        end_vo("s2", t0)

        # S3: Axiom 1 & 2 - Probability bar [0, 1]
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Tiên đề 1 & 2: P(E) ≥ 0 và P(Ω) = 1", 32, GREEN))
        bar_bg = Rectangle(width=7.2, height=0.65, color=DIM, fill_color=CELL, fill_opacity=1).move_to([0, -3.1, 0])
        bar_fill = Rectangle(width=0.05, height=0.65, color=GREEN, fill_color=GREEN, fill_opacity=0.85).align_to(bar_bg, LEFT).move_to([bar_bg.get_left()[0], -3.1, 0], aligned_edge=LEFT)
        p_tr = ValueTracker(0.0)
        bar_dyn = always_redraw(lambda: Rectangle(
            width=max(0.05, 7.2 * p_tr.get_value()), height=0.65, color=GREEN, fill_color=GREEN, fill_opacity=0.8
        ).move_to([bar_bg.get_left()[0] + 3.6 * p_tr.get_value(), -3.1, 0]))
        rd = always_redraw(lambda: para(f"Tổng xác suất đang tô = {p_tr.get_value():.2f}  (tối đa 1.00)", 24, GREEN, y=-4.0))
        self.play(FadeIn(bar_bg), FadeIn(bar_dyn), FadeIn(rd), run_time=0.8)
        self.play(p_tr.animate.set_value(0.50), run_time=2.0)
        self.wait(1.0)
        self.play(p_tr.animate.set_value(1.00), run_time=2.5)
        end_vo("s3", t0)

        # S4: Axiom 3 - Disjoint vs Overlapping union
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Tiên đề 3 & Quy tắc cộng tổng quát", 32, RED))
        self.remove(bar_bg, bar_dyn, rd)
        circ_a = Circle(radius=1.45, color=BLUE, fill_color=BLUE, fill_opacity=0.35).move_to([-1.6, -3.5, 0])
        circ_b = Circle(radius=1.45, color=GOLD, fill_color=GOLD, fill_opacity=0.35).move_to([1.6, -3.5, 0])
        lbl_a = Text("A (3/6)", font=FONT, font_size=22, color=BLUE).next_to(circ_a, UP, buff=0.15)
        lbl_b = Text("B (3/6)", font=FONT, font_size=22, color=GOLD).next_to(circ_b, UP, buff=0.15)
        st4 = para("Nếu A và B rời nhau: P(A ∪ B) = P(A) + P(B)", 23, WHITE, y=-5.4)
        self.play(FadeIn(circ_a), FadeIn(circ_b), FadeIn(lbl_a), FadeIn(lbl_b), ReplacementTransform(st, st4), run_time=1.8)
        st = st4
        self.wait(1.2)
        st5 = para("Khi chồng lấn {4, 6}: phải trừ đi P(A ∩ B) = 2/6 → còn 4/6!", 23, RED, y=-5.4)
        self.play(
            circ_a.animate.shift(RIGHT * 0.85), lbl_a.animate.shift(RIGHT * 0.85),
            circ_b.animate.shift(LEFT * 0.85), lbl_b.animate.shift(LEFT * 0.85),
            ReplacementTransform(st, st5),
            run_time=2.8
        )
        st = st5
        end_vo("s4", t0)

        # S5: Complement rule P(A^c) = 1 - P(A)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Quy tắc phần bù: P(Aᶜ) = 1 − P(A)", 32, GOLD))
        self.play(FadeOut(circ_a), FadeOut(circ_b), FadeOut(lbl_a), FadeOut(lbl_b), run_time=0.8)
        st6 = para("Đếm phần bù thường nhanh hơn nhiều: P(ít nhất 1 lần) = 1 − P(0 lần)", 23, GOLD, y=-3.6)
        self.play(
            *[dice[i][0].animate.set_fill(RED, opacity=0.45).set_stroke(RED, width=4) for i in (0, 2, 4)],
            *[dice[i][0].animate.set_fill(BLUE, opacity=0.25).set_stroke(BLUE, width=2) for i in (1, 3, 5)],
            ReplacementTransform(st, st6),
            run_time=2.5
        )
        st = st6
        end_vo("s5", t0)


        # S7: Conditional independence intuition
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Độc lập & Độc lập có điều kiện", 32, BLUE))
        st7 = para("Hai biến cố độc lập khi P(A ∩ B) = P(A)·P(B): biết B không làm đổi niềm tin về A!", 22, BLUE, y=-3.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Law of total probability
        t0 = start_vo("s8")
        c = swap_cap(self, c, cap("Xác suất toàn phần: Chia không gian Ω để tính", 30, GREEN))
        st8 = para("Chia Ω thành các mảnh rời nhau B₁, B₂... rồi cộng P(A|Bᵢ)·P(Bᵢ) để lấy P(A)!", 22, GREEN, y=-3.6)
        self.play(ReplacementTransform(st, st8), run_time=1.8)
        st = st8
        end_vo("s8", t0)

        # S6: Closing summary formula
        t0 = start_vo("s6")
        box = RoundedRectangle(width=7.8, height=1.8, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.2, 0])
        form = para("P(Ω) = 1   |   P(Aᶜ) = 1 − P(A)\nP(A ∪ B) = P(A) + P(B) − P(A ∩ B)", 24, GOLD, y=-5.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s6", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
