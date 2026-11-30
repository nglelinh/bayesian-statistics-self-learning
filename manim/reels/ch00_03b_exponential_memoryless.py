import json, os, math
from common import *

class ExponentialMemoryless(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 2.2) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Exponential: Thời gian chờ & Tính không nhớ", 32, GOLD)
        axes = Axes(x_range=[0, 5, 1], y_range=[0, 1.2, 0.3], x_length=7.4, y_length=4.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.0, 0])
        self.add(c)

        # S1: Exponential PDF for lambda = 1
        t0 = start_vo("s1")
        curve = axes.plot(lambda x: math.exp(-x), x_range=[0, 4.9], color=BLUE, stroke_width=4.5)
        st = para("Nếu Poisson có tốc độ λ = 1 sự kiện/giờ, thời gian chờ T ~ Exp(1)", 23, WHITE, y=-1.8)
        self.play(Create(axes), Create(curve), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Mean wait = 1/lambda
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Tốc độ λ càng lớn → Thời gian chờ 1/λ càng ngắn", 30, GREEN))
        curve2 = axes.plot(lambda x: 2.0 * math.exp(-2.0 * x) if 2.0*math.exp(-2.0*x) <= 1.2 else 1.2, x_range=[0.25, 4.9], color=GREEN, stroke_width=4)
        st2 = para("Tăng λ từ 1 lên 2: thời gian chờ trung bình E[T] = 1/λ giảm một nửa từ 1.0 xuống 0.5!", 22, GREEN, y=-1.8)
        self.play(Create(curve2), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: Memoryless property: P(T > t+s | T > s) = P(T > t)
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Tính chất không nhớ (Memoryless)", 32, RED))
        self.play(FadeOut(curve2), run_time=0.5)
        cut_line = DashedLine(axes.c2p(1.5, 0), axes.c2p(1.5, 1.1), color=RED, stroke_width=4)
        tail_area = axes.get_area(curve, x_range=[1.5, 4.9], color=RED, opacity=0.45)
        st3 = para("Giả sử bạn đã chờ 1.5 giờ mà chưa thấy sự kiện: cắt phần bên trái và chuẩn hóa lại...", 22, RED, y=-1.8)
        self.play(Create(cut_line), FadeIn(tail_area), ReplacementTransform(st, st3), run_time=2.5)
        st = st3
        end_vo("s3", t0)

        # S4: Rescaled tail equals original curve!
        t0 = start_vo("s4")
        shifted = axes.plot(lambda x: math.exp(-x), x_range=[0, 4.9], color=GOLD, stroke_width=5)
        st4 = para("Phần đuôi sau chuẩn hóa trùng khít lại với Exp(1) ban đầu! Quá khứ không làm thay đổi tương lai.", 22, GOLD, y=-1.8)
        self.play(Transform(tail_area, shifted), ReplacementTransform(st, st4), run_time=2.8)
        st = st4
        end_vo("s4", t0)

        # S5: Gamma-Poisson conjugate example from lesson (server error rate)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Ví dụ Bayes: Tốc độ lỗi máy chủ Gamma–Poisson", 30, BLUE))
        box_ex = RoundedRectangle(width=7.6, height=1.8, corner_radius=0.2, color=BLUE, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.4, 0])
        ex_txt = para("Prior: Gamma(α=2, β=1)  |  Quan sát: 3 giờ ghi nhận 12 lỗi\nPosterior: Gamma(2 + 12, 1 + 3) = Gamma(14, 4) → E[λ] = 3.5 lỗi/giờ", 22, WHITE, y=-3.4)
        self.play(FadeIn(box_ex), FadeIn(ex_txt), run_time=2.0)
        end_vo("s5", t0)


        # S7: Link between CDF of Exp and P(Poisson = 0)
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Cầu nối toán học: P(T > t) = P(K = 0 trong [0, t])", 29, BLUE))
        st7 = para("Chờ lâu hơn t giờ nghĩa là có đúng 0 sự kiện trong [0, t]: e⁻λᵗ·(λt)⁰/0! = e⁻λᵗ!", 22, BLUE, y=-1.8)
        self.play(ReplacementTransform(st, st7), run_time=2.0)
        st = st7
        end_vo("s7", t0)

        # S8: When Exponential fails (wear-out / Weibull)
        t0 = start_vo("s8")
        c = swap_cap(self, c, cap("Khi nào không dùng Exponential? Thiết bị hao mòn!", 29, RED))
        st8 = para("Nếu xác suất hỏng tăng dần theo tuổi thọ máy móc, hãy dùng Weibull hoặc Gamma!", 22, RED, y=-1.8)
        self.play(ReplacementTransform(st, st8), run_time=1.8)
        st = st8
        end_vo("s8", t0)

        # S6: Closing formula
        t0 = start_vo("s6")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.5, 0])
        form = para("f(t) = λ · e⁻λᵗ   |   E[T] = 1/λ   |   P(T > s + t | T > s) = P(T > t)", 23, GOLD, y=-5.5)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s6", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
