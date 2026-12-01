import json, os, math
from common import *

class LinearitySumVariance(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.15 (VIDEO 1/2)", "Tính tuyến tính của Kỳ vọng &\nPhương sai của Tổng hai Cổ phiếu")
        c = cap("Kỳ vọng cộng thẳng — nhưng Độ lệch chuẩn thì KHÔNG!", 28, GOLD)
        self.add(c)

        # S1: Two stocks X and Y each with SD = 10%
        t0 = start_vo("s1")
        bx = RoundedRectangle(width=3.4, height=1.5, corner_radius=0.18, color=BLUE, fill_color=CELL, fill_opacity=0.94).move_to([-2.0, 2.6, 0])
        by = RoundedRectangle(width=3.4, height=1.5, corner_radius=0.18, color=GREEN, fill_color=CELL, fill_opacity=0.94).move_to([2.0, 2.6, 0])
        tx = para("Cổ phiếu X\nE[X]=8%, SD=10%", 21, BLUE, x=-2.0, y=2.6, w=3.0)
        ty = para("Cổ phiếu Y\nE[Y]=8%, SD=10%", 21, GREEN, x=2.0, y=2.6, w=3.0)
        st = para("Gộp hai cổ phiếu X + Y: Kỳ vọng luôn bằng 8% + 8% = 16%, còn SD(X + Y) bằng mấy?", 21, WHITE, y=0.9, w=7.6)
        self.play(FadeIn(bx), FadeIn(by), FadeIn(tx), FadeIn(ty), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Interactive rho slider from +1 -> 0 -> -1 showing SD(X+Y) from 20% -> 14.1% -> 0%!
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Đổi tương quan ρ từ +1 → 0 → −1: SD(X+Y) thay đổi mạnh!", 27, GOLD))
        rho_tr = ValueTracker(1.0)
        bar_bg = Rectangle(width=6.8, height=0.6, color=DIM, fill_color=CELL, fill_opacity=1).move_to([0, -0.5, 0])
        bar_dyn = always_redraw(lambda: Rectangle(
            width=max(0.08, 6.8 * math.sqrt(max(0.0, 2.0 + 2.0 * rho_tr.get_value())) / 2.0),
            height=0.6, color=GOLD, fill_color=GOLD, fill_opacity=0.8
        ).move_to([-3.4 + 3.4 * math.sqrt(max(0.0, 2.0 + 2.0 * rho_tr.get_value())) / 2.0, -0.5, 0]))
        rd = always_redraw(lambda: para(
            f"ρ = {rho_tr.get_value():+.2f}  →  SD(X + Y) = {10.0 * math.sqrt(max(0.0, 2.0 + 2.0 * rho_tr.get_value())):.1f}%",
            25, GOLD, y=-1.4, w=7.4
        ))
        self.play(FadeIn(bar_bg), FadeIn(bar_dyn), FadeIn(rd), run_time=1.0)
        self.play(rho_tr.animate.set_value(0.0), run_time=2.2, rate_func=smooth)
        self.wait(0.8)
        self.play(rho_tr.animate.set_value(-1.0), run_time=2.2, rate_func=smooth)
        end_vo("s2", t0)

        # S3: Linearity of Expectation ALWAYS holds (even when dependent!)
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Siêu năng lực của Kỳ vọng: E[aX + bY] = aE[X] + bE[Y]", 27, BLUE))
        st3 = para("Tính tuyến tính của Kỳ vọng ĐÚNG MỌI LÚC — kể cả khi X và Y phụ thuộc chặt vào nhau!", 21, BLUE, y=0.9, w=7.6)
        self.play(ReplacementTransform(st, st3), run_time=1.8)
        st = st3
        end_vo("s3", t0)

        # S4: Variance scaling Var(aX + b) = a^2 Var(X)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Quy tắc biến đổi Phương sai: Var(aX + b) = a²·Var(X)", 28, GREEN))
        st4 = para("Cộng hằng số b chỉ tịnh tiến nên không đổi phương sai; nhân a làm phương sai nhân a²!", 21, GREEN, y=0.9, w=7.6)
        self.play(ReplacementTransform(st, st4), run_time=1.8)
        st = st4
        end_vo("s4", t0)

        # S5: Variance of sum formula: Var(X+Y) = Var(X) + Var(Y) + 2Cov(X,Y)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Số hạng chéo +2·Cov(X, Y): Bí mật của Đa dạng hóa!", 28, RED))
        st5 = para("Khi ρ = 0 (độc lập), SD = √(10² + 10²) = 14.1% < 20%; khi ρ = −1, rủi ro triệt tiêu về 0%!", 21, RED, y=0.9, w=7.6)
        self.play(rho_tr.animate.set_value(0.0), ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s5", t0)

        # S6: Bayesian regression prediction uncertainty needs Cov(alpha, beta)!
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Ứng dụng Bayes: Phương sai dự báo y = α + βx cần Cov(α, β)!", 26, BLUE))
        box_b = RoundedRectangle(width=7.6, height=1.5, corner_radius=0.2, color=BLUE, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.2, 0])
        b_txt = para("Var(α + βx) = Var(α) + x²·Var(β) + 2x·Cov(α, β)\nNếu bỏ quên Cov(α, β), khoảng dự báo sẽ sai lệch hoàn toàn!", 21, WHITE, y=-3.2, w=7.1)
        self.play(FadeIn(box_b), FadeIn(b_txt), run_time=2.0)
        end_vo("s6", t0)

        # S7: Variance of difference Var(X - Y) = Var(X) + Var(Y) - 2Cov(X, Y)
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Cẩn thận hiệu hai biến: Var(X − Y) VẪN CỘNG Var(X) + Var(Y)!", 26, RED))
        st7 = para("Trừ hai biến độc lập không làm phương sai trừ nhau — bất định cộng dồn thành Var(X) + Var(Y)!", 21, RED, y=0.9, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.4, 0])
        form = para("E[aX + bY] = aE[X] + bE[Y]   (luôn đúng!)\nVar(X ± Y) = Var(X) + Var(Y) ± 2·Cov(X, Y)", 22, GOLD, y=-5.4, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
