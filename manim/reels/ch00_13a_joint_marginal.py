import json, os
from common import *

class JointMarginalTable(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.13 (VIDEO 1/2)", "Phân phối Đồng thời p(x, y) &\nPhép Biên hóa (Marginalization)")
        c = cap("Bảng Phân phối Đồng thời 2×2 & Cộng Biên hóa", 30, GOLD)
        self.add(c)

        # S1: 2x2 Joint table cells with clean centered labels
        t0 = start_vo("s1")
        cells = VGroup()
        vals = [["0.30", "0.10"], ["0.15", "0.45"]]
        xs = [-1.4, 1.4]; ys = [2.6, 1.0]
        h_cols = [para("Y = 0", 24, BLUE, x=-1.4, y=3.7, w=2.2), para("Y = 1", 24, BLUE, x=1.4, y=3.7, w=2.2)]
        h_rows = [para("X = 0", 24, GREEN, x=-3.3, y=2.6, w=1.4), para("X = 1", 24, GREEN, x=-3.3, y=1.0, w=1.4)]
        rects = []
        for r in range(2):
            row_r = []
            for col in range(2):
                sq = RoundedRectangle(width=2.5, height=1.3, corner_radius=0.14, color=BLUE, fill_color=CELL, fill_opacity=0.94).move_to([xs[col], ys[r], 0])
                tx = Text(vals[r][col], font=FONT, font_size=30, color=WHITE).move_to(sq)
                cells.add(VGroup(sq, tx))
                row_r.append(sq)
            rects.append(row_r)
        st = para("Bảng đồng thời p(x, y): tổng 4 ô = 0.30 + 0.10 + 0.15 + 0.45 = 1.00!", 22, WHITE, y=-0.6, w=7.6)
        self.play(*[FadeIn(h) for h in h_cols + h_rows], FadeIn(cells), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Marginalize over Y (sum across rows -> P(X=0)=0.40, P(X=1)=0.60)
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Biên hóa theo hàng: Cộng gộp Y để lấy p(X)", 30, GREEN))
        m_r0 = para("→ 0.40", 26, GOLD, x=3.35, y=2.6, w=1.4)
        m_r1 = para("→ 0.60", 26, GOLD, x=3.35, y=1.0, w=1.4)
        st2 = para("Cộng ngang từng hàng: P(X=0) = 0.30 + 0.10 = 0.40;  P(X=1) = 0.15 + 0.45 = 0.60!", 21, GREEN, y=-0.6, w=7.6)
        self.play(
            rects[0][0].animate.set_stroke(GOLD, width=4), rects[0][1].animate.set_stroke(GOLD, width=4),
            FadeIn(m_r0), FadeIn(m_r1), ReplacementTransform(st, st2), run_time=2.5
        )
        st = st2
        end_vo("s2", t0)

        # S3: Marginalize over X (sum down columns -> P(Y=0)=0.45, P(Y=1)=0.55)
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Biên hóa theo cột: Cộng gộp X để lấy p(Y)", 30, BLUE))
        m_c0 = para("↓ 0.45", 26, GOLD, x=-1.4, y=-0.05, w=2.0)
        m_c1 = para("↓ 0.55", 26, GOLD, x=1.4, y=-0.05, w=2.0)
        st3 = para("Cộng dọc từng cột: P(Y=0) = 0.30 + 0.15 = 0.45;  P(Y=1) = 0.10 + 0.45 = 0.55!", 21, BLUE, y=-1.3, w=7.6)
        self.play(FadeIn(m_c0), FadeIn(m_c1), ReplacementTransform(st, st3), run_time=2.5)
        st = st3
        end_vo("s3", t0)

        # S4: Check independence: P(0,0) = 0.30 != 0.40 * 0.45 = 0.18!
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Kiểm tra độc lập: 0.30 ≠ 0.40 × 0.45 = 0.18 → Phụ thuộc!", 27, RED))
        st4 = para("Vì p(x, y) ≠ p(x)·p(y), hai biến X và Y phụ thuộc chặt vào nhau!", 22, RED, y=-1.3, w=7.6)
        self.play(rects[0][0].animate.set_fill(RED, opacity=0.35), ReplacementTransform(st, st4), run_time=2.0)
        st = st4
        end_vo("s4", t0)

        # S5: Why marginals alone lose information!
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Biết riêng biên p(X) và p(Y) KHÔNG khôi phục được p(X, Y)!", 26, GOLD))
        st5 = para("Hai bảng đồng thời khác hẳn nhau vẫn có thể có cùng tổng biên 0.40/0.60 và 0.45/0.55!", 21, GOLD, y=-1.3, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s5", t0)

        # S6: Bayesian Evidence p(y) = integral p(y, theta) dtheta
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Ứng dụng Bayes: Bằng chứng p(y) chính là Phép biên hóa!", 27, GREEN))
        box_b = RoundedRectangle(width=7.6, height=1.6, corner_radius=0.2, color=GREEN, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.1, 0])
        b_txt = para("p(θ, y) = p(y | θ)·p(θ)  →  Cộng/tích phân gộp θ ra bằng chứng p(y)!\nBiên hóa cũng giúp loại bỏ tham số nhiễu (như σ) khỏi hậu nghiệm.", 21, WHITE, y=-3.1, w=7.1)
        self.play(FadeIn(box_b), FadeIn(b_txt), run_time=2.0)
        end_vo("s6", t0)

        # S7: Continuous 2D surface volume = 1
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Mở rộng liên tục: Tổng thể tích dưới mặt f(x, y) = 1", 28, BLUE))
        st7 = para("Với biến liên tục, dấu tổng ∑ biến thành dấu tích phân ∫ để chiếu mặt 2D xuống từng trục!", 21, BLUE, y=-1.3, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.3, 0])
        form = para("p(x) = ∑ᵧ p(x, y)   |   p(y) = ∑ₓ p(x, y)\nPhân phối đồng thời chứa trọn vẹn cả biên lẫn cấu trúc phụ thuộc!", 22, GOLD, y=-5.3, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
