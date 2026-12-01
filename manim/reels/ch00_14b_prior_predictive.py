import json, os
import numpy as np
from common import *

class PriorPredictiveCheck(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.14 (VIDEO 2/2)", "Prior Predictive Check:\nBắt lỗi Tiên nghiệm trước khi chạm Dữ liệu")
        c = cap("Kiểm tra Tiên nghiệm (Prior Predictive Check)", 30, GOLD)
        self.add(c)

        # S1: Exam score domain [0, 10]
        t0 = start_vo("s1")
        axes = Axes(x_range=[-15, 25, 5], y_range=[0, 0.25, 0.05], x_length=7.4, y_length=4.0,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.2, 0])
        v0 = DashedLine(axes.c2p(0, 0), axes.c2p(0, 0.24), color=GREEN, stroke_width=3)
        v10 = DashedLine(axes.c2p(10, 0), axes.c2p(10, 0.24), color=GREEN, stroke_width=3)
        st = para("Bài toán: Dự báo điểm thi sinh viên (chỉ hợp lệ trong đoạn [0, 10] giữa hai vạch xanh!)", 21, WHITE, y=-1.6, w=7.6)
        self.play(Create(axes), Create(v0), Create(v10), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Bad vague prior Normal(0, 100) -> predicts scores -12 and +22!
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Prior quá rộng N(0, 10²): Sinh ra điểm thi −12 và +22!", 28, RED))
        rng = np.random.default_rng(14)
        bad_y = np.clip(rng.normal(0, 10, 60), -14.5, 24.5)
        bad_dots = VGroup(*[Dot(axes.c2p(x, 0.04 + (i % 5)*0.025), radius=0.07, color=RED) for i, x in enumerate(bad_y)])
        st2 = para("Thả prior phẳng N(0, 10²) rồi mô phỏng: quá nửa dữ liệu giả lập nằm ngoài [0, 10] — vô lý!", 21, RED, y=-1.6, w=7.6)
        self.play(LaggedStart(*[FadeIn(d) for d in bad_dots], lag_ratio=0.02), ReplacementTransform(st, st2), run_time=2.8)
        st = st2
        end_vo("s2", t0)

        # S3: Weakly informative prior Normal(6.5, 1.8) -> stays nicely in [0, 10]!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Sửa sang Prior thông tin yếu N(6.5, 1.8²): Hợp lý ngay!", 28, GREEN))
        good_y = np.clip(rng.normal(6.5, 1.8, 60), 0.2, 9.8)
        good_dots = VGroup(*[Dot(axes.c2p(x, 0.04 + (i % 5)*0.025), radius=0.07, color=GREEN) for i, x in enumerate(good_y)])
        st3 = para("Với N(6.5, 1.8²), hầu hết điểm sinh thử rơi gọn trong [1, 10] — vẫn đủ rộng để học từ dữ liệu!", 21, GREEN, y=-1.6, w=7.6)
        self.play(Transform(bad_dots, good_dots), ReplacementTransform(st, st3), run_time=2.5)
        st = st3
        end_vo("s3", t0)

        # S4: Prior Predictive works BEFORE seeing any real data (no peeking!)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Quy tắc vàng: Chạy Prior Predictive TRƯỚC khi xem y thật", 27, BLUE))
        st4 = para("Kiểm tra tiên nghiệm không hề gian lận nhìn dữ liệu — chỉ dùng kiến thức miền thực tế!", 21, BLUE, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st4), run_time=1.8)
        st = st4
        end_vo("s4", t0)

        # S5: Nonlinear link trap (e.g. Logistic regression prior N(0, 10) pushes p to 0 & 1!)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Bẫy phi tuyến: N(0, 10) trên thang Logit ép xác suất về 0 & 1!", 26, RED))
        box_t = RoundedRectangle(width=7.6, height=1.5, corner_radius=0.2, color=RED, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.3, 0])
        t_txt = para("Ở hồi quy Logistic, β ~ N(0, 10) tưởng là 'phẳng' nhưng qua hàm sigmoid\nlại dồn toàn bộ xác suất về sát 0% và 100%! Hãy dùng N(0, 1.5)!", 21, WHITE, y=-3.3, w=7.1)
        self.play(FadeIn(box_t), FadeIn(t_txt), run_time=2.0)
        end_vo("s5", t0)

        # S6: Posterior Predictive Check (PPC) after fitting
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Sau khi khớp dữ liệu: Chạy tiếp Posterior Predictive Check", 27, GOLD))
        st6 = para("So sánh dữ liệu sinh lại từ hậu nghiệm y_rep với y thật để kiểm tra mô hình khớp tốt chưa!", 21, GOLD, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: In PyMC it is just 1 line: pm.sample_prior_predictive()
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Trong PyMC chỉ mất 1 dòng: pm.sample_prior_predictive()", 28, GREEN))
        st7 = para("Biến bước kiểm tra này thành thói quen bắt buộc trước mỗi lần nhấn nút chạy MCMC!", 21, GREEN, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.4, 0])
        form = para("θ_sim ~ p(θ)  →  y_sim ~ p(y | θ_sim)\nNếu y_sim vô lý với thực tế, hãy siết lại Prior trước khi chạy MCMC!", 21, GOLD, y=-5.4, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
