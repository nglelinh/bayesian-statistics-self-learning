import json, os
from scipy import stats
from common import *

class BetaPseudocounts(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 3.2) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Beta(α, β): Phân phối trên [0, 1] & Dữ liệu ảo", 31, GOLD)
        axes = Axes(x_range=[0, 1, 0.2], y_range=[0, 4.5, 1], x_length=7.4, y_length=4.5,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        self.add(c)

        # S1: Beta(1, 1) = Uniform
        t0 = start_vo("s1")
        curve = axes.plot(lambda x: stats.beta.pdf(x, 1, 1), x_range=[0.01, 0.99], color=BLUE, stroke_width=4.5)
        st = para("Beta(1, 1) phẳng tuyệt đối trên [0, 1]: không thiên vị bất kỳ tỷ lệ p nào", 23, WHITE, y=-2.0)
        self.play(Create(axes), Create(curve), FadeIn(st), run_time=2.2)
        end_vo("s1", t0)

        # S2: Beta(0.5, 0.5) = U-shape (extreme beliefs)
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("α, β < 1 → Hình chữ U (tin vào hai cực 0 hoặc 1)", 30, RED))
        c_u = axes.plot(lambda x: min(4.4, stats.beta.pdf(x, 0.5, 0.5)), x_range=[0.02, 0.98], color=RED, stroke_width=4.5)
        st2 = para("Beta(0.5, 0.5): xác suất dồn về gần 0 và gần 1 (tiên nghiệm Jeffreys!)", 23, RED, y=-2.0)
        self.play(Transform(curve, c_u), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: Beta(2, 8) = skewed toward 20%
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("α < β → Lệch trái (kỳ vọng α / (α+β) nhỏ)", 30, GREEN))
        c_sk = axes.plot(lambda x: min(4.4, stats.beta.pdf(x, 2, 8)), x_range=[0.01, 0.99], color=GREEN, stroke_width=4.5)
        st3 = para("Beta(2, 8): tương đương 2 thành công ảo & 8 thất bại ảo → trung bình 2/10 = 20%", 22, GREEN, y=-2.0)
        self.play(Transform(curve, c_sk), ReplacementTransform(st, st3), run_time=2.5)
        st = st3
        end_vo("s3", t0)

        # S4: Beta(7, 3) & Beta(70, 30) - lesson worked example (7/10 vs 70/100)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("So sánh Beta(7, 3) và Beta(70, 30): cùng tâm 70%", 30, GOLD))
        c_73 = axes.plot(lambda x: min(4.4, stats.beta.pdf(x, 7, 3)), x_range=[0.01, 0.99], color=GOLD, stroke_width=4.5)
        st4 = para("Beta(7, 3): tâm 70%, dải rộng (mới có 10 quan sát ảo)...", 23, GOLD, y=-2.0)
        self.play(Transform(curve, c_73), ReplacementTransform(st, st4), run_time=2.2)
        st = st4
        c_7030 = axes.plot(lambda x: min(4.4, stats.beta.pdf(x, 70, 30)), x_range=[0.01, 0.99], color=BLUE, stroke_width=4.5)
        st5 = para("Beta(70, 30): cùng tâm 70%, nhưng tổng α+β = 100 khiến chuông nhọn gấp nhiều lần!", 22, BLUE, y=-2.0)
        self.play(Create(c_7030), ReplacementTransform(st, st5), run_time=2.5)
        st = st5
        end_vo("s4", t0)

        # S5: Normalizing constant B(alpha, beta)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Hằng số chuẩn hóa B(α, β) = Γ(α)Γ(β)/Γ(α+β)", 29, WHITE))
        box_ex = RoundedRectangle(width=7.6, height=1.6, corner_radius=0.2, color=BLUE, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.5, 0])
        ex_txt = para("Phần nhân p^(α−1) · (1−p)^(β−1) quyết định HÌNH DÁNG;\nHằng số 1 / B(α, β) chỉ đẩy toàn bộ diện tích dưới đường cong về đúng 1!", 22, WHITE, y=-3.5)
        self.play(FadeIn(box_ex), FadeIn(ex_txt), run_time=2.0)
        end_vo("s5", t0)


        # S7: Worked example: 7/10 vs Beta(1,1) update
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Ví dụ số: Từ Beta(1, 1) sau 7 thắng 3 thua → Beta(8, 4)", 28, GREEN))
        st7 = para("Bắt đầu phẳng Beta(1,1), gặp 7/10 thành công → hậu nghiệm Beta(8, 4) có mode = 7/10 = 0.70!", 22, GREEN, y=-2.0)
        self.play(ReplacementTransform(st, st7), run_time=2.0)
        st = st7
        end_vo("s7", t0)

        # S8: Numerical stability with log-beta (betaln)
        t0 = start_vo("s8")
        c = swap_cap(self, c, cap("Ổn định số khi tính hàm Beta: Luôn dùng log-gamma!", 29, RED))
        st8 = para("Với α, β lớn như 700 và 300, Γ(1000) bị tràn số — máy tính luôn tính exp(gammaln)!", 22, RED, y=-2.0)
        self.play(ReplacementTransform(st, st8), run_time=1.8)
        st = st8
        end_vo("s8", t0)

        # S6: Closing summary
        t0 = start_vo("s6")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.5, 0])
        form = para("Beta(α, β): E[p] = α / (α + β)   |   Cỡ mẫu ảo = α + β\nPrior liên hợp chuẩn mực cho mọi bài toán xác suất p ∈ [0, 1]!", 22, GOLD, y=-5.5)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s6", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
