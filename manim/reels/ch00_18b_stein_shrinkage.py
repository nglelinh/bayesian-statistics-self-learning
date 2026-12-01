import json, os
from common import *

class SteinBayesShrinkage(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.18 (VIDEO 2/2)", "Đánh đổi Bias–Variance &\nNghịch lý Co cụm Stein / Bayes")
        c = cap("Đánh đổi Bias–Variance: Chấp nhận chút Bias để giảm mạnh Var!", 26, GOLD)
        self.add(c)

        # S1: U-shaped Total Error = Bias^2 + Variance curve
        t0 = start_vo("s1")
        axes = Axes(x_range=[0, 6, 1], y_range=[0, 5, 1], x_length=7.4, y_length=4.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.2, 0])
        bias_c = axes.plot(lambda x: 3.6 * ((6 - x)/6)**2.2 + 0.15, x_range=[0.2, 5.8], color=BLUE, stroke_width=3.5)
        var_c = axes.plot(lambda x: 0.12 * (x**2) + 0.15, x_range=[0.2, 5.8], color=RED, stroke_width=3.5)
        tot_c = axes.plot(lambda x: min(4.8, 3.6*((6-x)/6)**2.2 + 0.12*(x**2) + 0.3), x_range=[0.2, 5.8], color=GOLD, stroke_width=4.5)
        st = para("Độ phức tạp tăng: Bias² (xanh) giảm, Variance (đỏ) vọt lên → Tổng sai số (vàng) có đáy hình chữ U!", 21, WHITE, y=-1.6, w=7.6)
        self.play(Create(axes), Create(bias_c), Create(var_c), Create(tot_c), FadeIn(st), run_time=3.0)
        end_vo("s1", t0)

        # S2: Mark optimal sweet spot
        t0 = start_vo("s2")
        opt_dot = Dot(axes.c2p(2.75, 1.85), radius=0.14, color=GREEN)
        st2 = para("Điểm tối ưu xanh lá không nằm ở mô hình đơn giản nhất hay phức tạp nhất — mà ở điểm cân bằng!", 21, GREEN, y=-1.6, w=7.6)
        self.play(FadeIn(opt_dot, scale=1.6), ReplacementTransform(st, st2), run_time=2.0)
        st = st2
        end_vo("s2", t0)

        # S3: Charles Stein (1956) paradox: shrinking toward 0 beats MLE in >= 3 dimensions!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Nghịch lý Stein (1956): Co nhẹ về tâm thắng mọi ước lượng không chệch!", 25, GOLD))
        box_s = RoundedRectangle(width=7.6, height=1.6, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.3, 0])
        s_txt = para("Ở từ 3 chiều trở lên, kéo các ước lượng MLE co nhẹ về trung bình chung\ntạo ra một chút Bias nhưng giảm mạnh Variance → tổng MSE luôn thấp hơn!", 21, WHITE, y=-3.3, w=7.1)
        self.play(FadeIn(box_s), FadeIn(s_txt), run_time=2.2)
        end_vo("s3", t0)

        # S4: Bayesian Prior = Principled Shrinkage (Regularization)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Prior Bayes = Điều chuẩn có cơ sở xác suất!", 29, BLUE))
        st4 = para("Prior Normal(0, τ²) trên hệ số hồi quy chính là Ridge L2; Prior Laplace chính là Lasso L1!", 21, BLUE, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st4), run_time=2.0)
        st = st4
        end_vo("s4", t0)

        # S5: Small sample example: 1/1 conversion = 100% (MLE) vs Beta(2,8) -> 27% (Bayes)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Ví dụ mẫu cực nhỏ: 1 khách mua 1/1 → MLE nói 100%!", 28, RED))
        st5 = para("MLE kết luận tỷ lệ chuyển đổi 100% (quá cực đoan!); Bayes co nhẹ về 27% nhờ prior hợp lý!", 21, RED, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s5", t0)

        # S6: Hierarchical Shrinkage (Partial Pooling) in Chapter 9
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Cầu nối Chương 9: Mô hình phân cấp tự học mức độ co cụm!", 27, GREEN))
        st6 = para("Thay vì chọn tay hệ số phạt λ, mô hình Bayes phân cấp tự học mức co cụm từ phương sai giữa các nhóm!", 21, GREEN, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Point estimate vs Full Posterior
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Vượt qua ước lượng điểm: Giữ nguyên toàn bộ phân phối hậu nghiệm", 26, GOLD))
        st7 = para("Bayes không ép bạn chọn 1 con số duy nhất — nó truyền trọn vẹn độ bất định tới tận dự báo cuối!", 21, GOLD, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.4, 0])
        form = para("Co cụm Bayes (Prior) = Đánh đổi chút Bias để hạ mạnh Variance!\nĐặc biệt cứu nguy khi mẫu nhỏ hoặc mô hình nhiều tham số.", 21, GOLD, y=-5.4, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
