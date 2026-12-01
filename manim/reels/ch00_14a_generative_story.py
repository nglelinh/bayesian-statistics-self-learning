import json, os
from common import *

class GenerativeStory(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.14 (VIDEO 1/2)", "Mô hình Thống kê là gì?\nCâu chuyện Sinh dữ liệu (Generative Story)")
        c = cap("Mô hình Thống kê = Câu chuyện Sinh dữ liệu", 31, GOLD)
        self.add(c)

        # S1: 3-tier generative flow: Hyperparameters -> Parameters -> Observed Data
        t0 = start_vo("s1")
        b1 = RoundedRectangle(width=6.6, height=1.2, corner_radius=0.18, color=BLUE, fill_color=CELL, fill_opacity=0.94).move_to([0, 3.6, 0])
        t1 = para("1. Siêu tham số φ  (VD: α₀ = 2, β₀ = 8)", 22, BLUE, y=3.6, w=6.1)
        b2 = RoundedRectangle(width=6.6, height=1.2, corner_radius=0.18, color=GOLD, fill_color=CELL, fill_opacity=0.94).move_to([0, 1.5, 0])
        t2 = para("2. Tham số ẩn θ ~ Prior p(θ | φ)", 22, GOLD, y=1.5, w=6.1)
        b3 = RoundedRectangle(width=6.6, height=1.2, corner_radius=0.18, color=GREEN, fill_color=CELL, fill_opacity=0.94).move_to([0, -0.6, 0])
        t3 = para("3. Dữ liệu quan sát y ~ Likelihood p(y | θ)", 22, GREEN, y=-0.6, w=6.1)
        a1 = Arrow(b1.get_bottom(), b2.get_top(), buff=0.1, color=BLUE)
        a2 = Arrow(b2.get_bottom(), b3.get_top(), buff=0.1, color=GOLD)
        st = para("Viết mô hình Bayes là kể rõ dữ liệu y được sinh ra như thế nào từ θ!", 22, WHITE, y=-2.0, w=7.6)
        self.play(FadeIn(b1), FadeIn(t1), Create(a1), FadeIn(b2), FadeIn(t2), Create(a2), FadeIn(b3), FadeIn(t3), FadeIn(st), run_time=3.0)
        end_vo("s1", t0)

        # S2: Forward arrow = Simulation (Generative)
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Chiều thuận (Từ trên xuống): Mô phỏng sinh dữ liệu", 29, GREEN))
        st2 = para("Khi đã có θ, ta quay số theo Likelihood để tạo ra các bộ dữ liệu giả lập y_sim!", 22, GREEN, y=-2.0, w=7.6)
        self.play(a1.animate.set_color(GREEN), a2.animate.set_color(GREEN), ReplacementTransform(st, st2), run_time=2.0)
        st = st2
        end_vo("s2", t0)

        # S3: Backward arrow = Bayesian Inference!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Chiều ngược (Từ dưới lên): Suy diễn ngược tìm θ từ y!", 28, RED))
        rev = CurvedArrow(b3.get_right() + RIGHT*0.15, b2.get_right() + RIGHT*0.15, angle=0.6, color=RED, stroke_width=5)
        st3 = para("Đời thực ta chỉ thấy y ở đáy — Định lý Bayes đảo ngược mũi tên để suy ra p(θ | y)!", 21, RED, y=-2.0, w=7.6)
        self.play(Create(rev), ReplacementTransform(st, st3), run_time=2.2)
        st = st3
        end_vo("s3", t0)

        # S4: Parameter vs Data vs Hyperparameter
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Phân biệt rõ: Dữ liệu y vs Tham số θ vs Siêu tham số φ", 27, BLUE))
        st4 = para("Dữ liệu y là hằng số đã quan sát; Tham số θ là ẩn số cần học; Siêu tham số φ do ta chọn!", 21, BLUE, y=-2.0, w=7.6)
        self.play(ReplacementTransform(st, st4), run_time=1.8)
        st = st4
        end_vo("s4", t0)

        # S5: Signal + Noise decomposition
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Mọi mô hình đều tách: Dữ liệu = Tín hiệu + Nhiễu", 29, GOLD))
        st5 = para("Ví dụ hồi quy tuyến tính: μᵢ = α + β·xᵢ (tín hiệu) và yᵢ ~ Normal(μᵢ, σ) (nhiễu đo)!", 21, GOLD, y=-2.0, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=1.8)
        st = st5
        end_vo("s5", t0)

        # S6: George Box quote
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("George Box: 'Mọi mô hình đều sai, nhưng có mô hình hữu ích'", 26, GREEN))
        box_q = RoundedRectangle(width=7.6, height=1.5, corner_radius=0.2, color=GREEN, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.5, 0])
        q_txt = para("Mô hình là bản đồ đơn giản hóa thực tại — giá trị nằm ở khả năng\ngiải thích cấu trúc, đo bất định và dự báo tốt trên dữ liệu mới!", 21, WHITE, y=-3.5, w=7.1)
        self.play(FadeIn(box_q), FadeIn(q_txt), run_time=1.8)
        end_vo("s6", t0)

        # S7: Iterative Bayesian Workflow (Box's Loop)
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Vòng lặp Box: Xây → Khớp → Kiểm chứng → Cải tiến", 29, BLUE))
        st7 = para("Không ai viết ra mô hình hoàn hảo ngay lần đầu — ta liên tục kiểm tra phần dư để nâng cấp!", 21, BLUE, y=-2.0, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.4, 0])
        form = para("Mô hình Bayes = Prior p(θ | φ)  +  Likelihood p(y | θ)\nHiểu câu chuyện sinh dữ liệu trước khi gọi hàm fit()!", 22, GOLD, y=-5.4, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
