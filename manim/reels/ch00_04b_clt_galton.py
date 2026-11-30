import json, os, math
import numpy as np
from common import *

class GaltonCltIntuition(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 3.2) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Trực giác CLT: Tại sao tổng lại ra hình Chuông?", 30, GOLD)
        axes = Axes(x_range=[0, 1, 0.2], y_range=[0, 3.6, 1], x_length=7.4, y_length=4.4,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        self.add(c)

        rng = np.random.default_rng(7)
        def hist_bars(samples, bins=16, color=BLUE):
            counts, edges = np.histogram(samples, bins=bins, range=(0, 1), density=True)
            g = VGroup()
            w = (7.4 / bins) * 0.86
            for i, cnt in enumerate(counts):
                xc = 0.5 * (edges[i] + edges[i+1])
                h = max(0.03, min(3.5, cnt) * (4.4 / 3.6))
                r = Rectangle(width=w, height=h, color=color, fill_color=color, fill_opacity=0.68, stroke_width=1.5)
                r.move_to(axes.c2p(xc, 0) + UP * (h / 2))
                g.add(r)
            return g

        # S1: n = 1 (Uniform[0, 1] - flat!)
        t0 = start_vo("s1")
        s1_data = rng.uniform(0, 1, 4000)
        bars = hist_bars(s1_data, color=BLUE)
        st = para("n = 1: Một biến ngẫu nhiên Đều Uniform(0, 1) — hoàn toàn phẳng, không hề có chuông!", 23, WHITE, y=-2.0)
        self.play(Create(axes), FadeIn(bars), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: n = 2 (Triangle!)
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Trung bình n = 2 biến Đều → Hình tam giác!", 31, GREEN))
        s2_data = rng.uniform(0, 1, (4000, 2)).mean(axis=1)
        bars2 = hist_bars(s2_data, color=GREEN)
        st2 = para("Cộng 2 biến Đều rồi chia 2: các cực trị hiếm đi, giá trị ở giữa (0.5) tụ lại thành tam giác!", 22, GREEN, y=-2.0)
        self.play(Transform(bars, bars2), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: n = 10 -> smooth Bell curve!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Trung bình n = 10 biến → Đường cong Chuẩn!", 31, GOLD))
        s10_data = rng.uniform(0, 1, (4000, 10)).mean(axis=1)
        bars10 = hist_bars(s10_data, color=GOLD)
        bell = axes.plot(lambda x: min(3.5, math.exp(-0.5*((x-0.5)/0.091)**2)/(0.091*math.sqrt(2*math.pi))), x_range=[0.05, 0.95], color=RED, stroke_width=4)
        st3 = para("n = 10: Histogram tự động ôm khít đường cong Chuẩn, dù biến gốc là phân phối Đều!", 22, GOLD, y=-2.0)
        self.play(Transform(bars, bars10), Create(bell), ReplacementTransform(st, st3), run_time=2.8)
        st = st3
        end_vo("s3", t0)

        # S4: Even skewed Exponential sums become Normal!
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Kể cả dữ liệu lệch (Exponential) cũng hội tụ về Chuẩn!", 29, BLUE))
        s_exp = np.clip(rng.exponential(0.5, (4000, 25)).mean(axis=1), 0, 0.99)
        bars_exp = hist_bars(s_exp, color=BLUE)
        bell_exp = axes.plot(lambda x: min(3.5, math.exp(-0.5*((x-0.5)/0.10)**2)/(0.10*math.sqrt(2*math.pi))), x_range=[0.05, 0.95], color=GOLD, stroke_width=4)
        st4 = para("Trung bình 25 biến Exponential cực lệch vẫn tiến về đúng đường chuông đối xứng!", 22, BLUE, y=-2.0)
        self.play(Transform(bars, bars_exp), Transform(bell, bell_exp), ReplacementTransform(st, st4), run_time=2.8)
        st = st4
        end_vo("s4", t0)

        # S5: When NOT to use Normal
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Khi nào KHÔNG nên dùng phân phối Normal?", 31, RED))
        warn_box = RoundedRectangle(width=7.6, height=1.8, corner_radius=0.2, color=RED, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.5, 0])
        warn_txt = para("• Dữ liệu có ngoại lai nặng / đuôi dày (tài chính, thu nhập) → dùng Student-t\n• Dữ liệu đếm không âm hoặc tỷ lệ [0, 1] → dùng Poisson hoặc Beta", 21, WHITE, y=-3.5)
        self.play(FadeIn(warn_box), FadeIn(warn_txt), run_time=2.0)
        end_vo("s5", t0)


        # S7: Convergence rate 1/sqrt(n)
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Tốc độ co hẹp theo 1/√n: Muốn giảm sai số 2 lần cần 4× mẫu", 28, GOLD))
        st7 = para("Độ rộng chuông của trung bình mẫu tỷ lệ với σ/√n: tăng cỡ mẫu 100 lần giảm sai số 10 lần!", 22, GOLD, y=-2.0)
        self.play(ReplacementTransform(st, st7), run_time=2.0)
        st = st7
        end_vo("s7", t0)

        # S8: Bridge to Bayesian Bernstein-von Mises
        t0 = start_vo("s8")
        c = swap_cap(self, c, cap("Liên hệ Bayes: Hậu nghiệm tiến về Normal khi n lớn", 29, BLUE))
        st8 = para("Định lý Bernstein–von Mises đảm bảo hậu nghiệm liên tục dần có hình chuông Chuẩn quanh MLE!", 22, BLUE, y=-2.0)
        self.play(ReplacementTransform(st, st8), run_time=1.8)
        st = st8
        end_vo("s8", t0)

        # S6: Closing takeaway
        t0 = start_vo("s6")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.5, 0])
        form = para("CLT: (X̄ₙ − μ) / (σ/√n)  →  N(0, 1) khi n lớn\nCầu nối sang xấp xỉ Laplace & định lý Bernstein–von Mises!", 22, GOLD, y=-5.5)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s6", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
