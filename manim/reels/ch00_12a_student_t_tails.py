import json, os, math
from scipy import stats
from common import *

class StudentTHeavyTails(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.12 (VIDEO 1/2)", "Phân phối Student-t:\nTại sao mẫu nhỏ tạo ra Đuôi dày?")
        c = cap("Câu chuyện nhà máy bia Guinness & Phân phối Student-t", 29, GOLD)
        self.add(c)

        # S1: Standard Normal N(0, 1)
        t0 = start_vo("s1")
        axes = Axes(x_range=[-5, 5, 1], y_range=[0, 0.48, 0.1], x_length=7.4, y_length=4.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.1, 0])
        c_norm = axes.plot(lambda x: stats.norm.pdf(x), x_range=[-4.8, 4.8], color=BLUE, stroke_width=4)
        st = para("Nếu biết chính xác σ của quần thể, (x̄ − μ)/(σ/√n) theo chuẩn N(0, 1) màu xanh dương", 21, WHITE, y=-1.7, w=7.6)
        self.play(Create(axes), Create(c_norm), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Replace sigma with sample s (df = 2) -> Student-t heavy tails!
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Thay σ bằng s ở mẫu nhỏ (df = 2): Đuôi phình dày hẳn!", 28, RED))
        c_t2 = axes.plot(lambda x: stats.t.pdf(x, df=2), x_range=[-4.8, 4.8], color=RED, stroke_width=4.5)
        st2 = para("Khi n = 3 (df = 2), s dao động mạnh → đỉnh thấp xuống nhưng hai đuôi đỏ phình dày hơn nhiều!", 21, RED, y=-1.7, w=7.6)
        self.play(Create(c_t2), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: Increase df = 2 -> 5 -> 30 -> converges to Normal!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Tăng bậc tự do ν = n − 1: t(ν) hội tụ dần về Normal!", 28, GOLD))
        c_t5 = axes.plot(lambda x: stats.t.pdf(x, df=5), x_range=[-4.8, 4.8], color=GOLD, stroke_width=4.5)
        st3 = para("Tại ν = 5, đường vàng nhích dần lên gần đường Chuẩn xanh dương...", 22, GOLD, y=-1.7, w=7.6)
        self.play(Transform(c_t2, c_t5), ReplacementTransform(st, st3), run_time=2.2)
        st = st3
        c_t30 = axes.plot(lambda x: stats.t.pdf(x, df=30), x_range=[-4.8, 4.8], color=GREEN, stroke_width=4)
        st4 = para("Khi ν ≥ 30, Student-t màu xanh lá gần như trùng khít hoàn toàn với phân phối Chuẩn!", 21, GREEN, y=-1.7, w=7.6)
        self.play(Transform(c_t2, c_t30), ReplacementTransform(st, st4), run_time=2.2)
        st = st4
        end_vo("s3", t0)

        # S4: Critical value comparison (1.96 vs 4.30 at df=2)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Giá trị tới hạn 95%: 1.96 (Normal) vs 4.30 (t với df = 2)!", 27, RED))
        box_m = RoundedRectangle(width=7.6, height=1.6, corner_radius=0.2, color=RED, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.3, 0])
        m_txt = para("Dùng nhầm 1.96 khi n = 3 sẽ làm khoảng tin cậy quá hẹp!\nPhân phối t buộc bạn mở rộng tới ±4.30 để bù cho bất định của s.", 21, WHITE, y=-3.3, w=7.1)
        self.play(FadeIn(box_m), FadeIn(m_txt), run_time=2.0)
        end_vo("s4", t0)

        # S5: Bayesian origin of Student-t (Marginalizing unknown sigma^2)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Nguồn gốc Bayes: Tích phân hóa σ² tự sinh ra Student-t!", 28, BLUE))
        st5 = para("Trong mô hình Normal–Inverse-Gamma, khi biên hóa phương sai chưa biết σ², hậu nghiệm của μ chính là t!", 21, BLUE, y=-1.7, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s5", t0)

        # S6: Scale mixture of Normals intuition
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Trực giác: Student-t là hỗn hợp vô hạn các phân phối Chuẩn", 27, GOLD))
        st6 = para("Trộn các phân phối Chuẩn có phương sai khác nhau sẽ tạo ra hai đuôi dày hấp thụ ngoại lai rất tốt!", 21, GOLD, y=-1.7, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Degrees of freedom nu controls tail thickness
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("ν càng nhỏ đuôi càng dày; ν = 1 là phân phối Cauchy!", 28, GREEN))
        st7 = para("Tại ν = 1 (Cauchy), đuôi dày đến mức trung bình và phương sai không tồn tại (vô hạn)!", 21, GREEN, y=-1.7, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.3, 0])
        form = para("t = (x̄ − μ₀) / (s / √n) ~ t(ν = n − 1)\nMẫu nhỏ → dùng Student-t để phản ánh đúng bất định của s!", 22, GOLD, y=-5.3, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
