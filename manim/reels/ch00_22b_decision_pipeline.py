import json, os
from common import *

class BayesianDecisionPipeline(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.22 (VIDEO 2/2)", "Đường ống Bayes Thực chiến:\nTừ Dữ liệu Thô đến Quyết định Tối ưu")
        c = cap("Tổng kết Chương 00: Toàn cảnh Hệ sinh thái Bayes", 29, GOLD)
        self.add(c)

        # S1: 4-stage pipeline boxes
        t0 = start_vo("s1")
        b1 = RoundedRectangle(width=7.4, height=1.05, corner_radius=0.15, color=BLUE, fill_color=CELL, fill_opacity=0.94).move_to([0, 3.8, 0])
        t1 = para("1. Khám phá & Mô hình sinh: EDA + Prior p(θ) + Likelihood", 21, BLUE, y=3.8, w=6.9)
        b2 = RoundedRectangle(width=7.4, height=1.05, corner_radius=0.15, color=GOLD, fill_color=CELL, fill_opacity=0.94).move_to([0, 2.1, 0])
        t2 = para("2. Tính toán ổn định: Log-prob + Log-Sum-Exp + MCMC", 21, GOLD, y=2.1, w=6.9)
        b3 = RoundedRectangle(width=7.4, height=1.05, corner_radius=0.15, color=GREEN, fill_color=CELL, fill_opacity=0.94).move_to([0, 0.4, 0])
        t3 = para("3. Kiểm chứng chặt chẽ: PPC + Calibration + R̂ / ESS", 21, GREEN, y=0.4, w=6.9)
        b4 = RoundedRectangle(width=7.4, height=1.05, corner_radius=0.15, color=RED, fill_color=CELL, fill_opacity=0.94).move_to([0, -1.3, 0])
        t4 = para("4. Lý thuyết Quyết định: Tối thiểu hóa Kỳ vọng Tổn thất!", 21, RED, y=-1.3, w=6.9)
        a1 = Arrow(b1.get_bottom(), b2.get_top(), buff=0.06, color=BLUE)
        a2 = Arrow(b2.get_bottom(), b3.get_top(), buff=0.06, color=GOLD)
        a3 = Arrow(b3.get_bottom(), b4.get_top(), buff=0.06, color=GREEN)
        st = para("Mọi khái niệm rời rạc ở Chương 00 ghép khít vào 4 mắt xích của một hệ thống AI/DS hiện đại!", 21, WHITE, y=-2.5, w=7.6)
        self.play(FadeIn(b1), FadeIn(t1), Create(a1), FadeIn(b2), FadeIn(t2), Create(a2),
                  FadeIn(b3), FadeIn(t3), Create(a3), FadeIn(b4), FadeIn(t4), FadeIn(st), run_time=3.2)
        end_vo("s1", t0)

        # S2: Application 1 — Online A/B Testing & Multi-Armed Bandits
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Ứng dụng 1: A/B Testing & Thompson Sampling trực tuyến", 27, BLUE))
        st2 = para("Thay vì chờ p-value cố định, tính thẳng P(B tốt hơn A) và tự động điều hướng lưu lượng!", 21, BLUE, y=-2.5, w=7.6)
        self.play(b1.animate.set_stroke(BLUE, width=5), ReplacementTransform(st, st2), run_time=2.0)
        st = st2
        end_vo("s2", t0)

        # S3: Application 2 — Supply Chain & Asymmetric Loss
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Ứng dụng 2: Chuỗi cung ứng & Hàm tổn thất Bất đối xứng", 27, RED))
        st3 = para("Thiếu hàng mất lãi gấp 4× tồn kho → KHÔNG đặt hàng theo trung bình, mà chọn phân vị 80% hậu nghiệm!", 21, RED, y=-2.5, w=7.6)
        self.play(b4.animate.set_stroke(RED, width=5), ReplacementTransform(st, st3), run_time=2.0)
        st = st3
        end_vo("s3", t0)

        # S4: Application 3 — Medical Diagnosis & Risk-Aware AI
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Ứng dụng 3: Chẩn đoán Y khoa & AI nhận biết Bất định", 27, GREEN))
        st4 = para("Khi bất định hậu nghiệm quá rộng, hệ thống AI tự động chuyển ca khó cho bác sĩ thay vì đoán liều!", 21, GREEN, y=-2.5, w=7.6)
        self.play(b3.animate.set_stroke(GREEN, width=5), ReplacementTransform(st, st4), run_time=2.0)
        st = st4
        end_vo("s4", t0)

        # S5: Decision Theory formula: a* = argmin E[Loss(a, theta) | y]
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Hành động tối ưu = Cực tiểu hóa Kỳ vọng Tổn thất Hậu nghiệm", 25, GOLD))
        box_d = RoundedRectangle(width=7.6, height=1.35, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.7, 0])
        d_txt = para("a* = argminₐ  ∫ Loss(a, θ)·p(θ | y) dθ\nDùng ngay mẫu MCMC để tính kỳ vọng tổn thất cho mọi phương án a!", 21, WHITE, y=-3.7, w=7.1)
        self.play(FadeIn(box_d), FadeIn(d_txt), run_time=2.0)
        end_vo("s5", t0)

        # S6: Why Chapter 00 foundations matter for Chapters 1–11
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Từ Chương 00 bước sang Chương 01: Định lý Bayes đầy đủ!", 27, BLUE))
        st6 = para("Bạn đã đủ trọn bộ vũ khí: Xác suất, Phân phối, Đại số, Giải tích, Log-prob và Mô phỏng!", 21, BLUE, y=-2.5, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Mindset shift: Embracing uncertainty as a superpower
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Thay đổi tư duy: Đo lường sự không chắc chắn là siêu năng lực!", 26, GREEN))
        st7 = para("Không che giấu bất định sau 1 con số điểm — hãy biểu diễn, lan truyền và ra quyết định trên toàn phân phối!", 21, GREEN, y=-2.5, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.35, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.4, 0])
        form = para("Dữ liệu → Mô hình sinh → Hậu nghiệm p(θ | y) → Quyết định tối ưu a*!\nChào mừng bạn bước vào Chương 01 của Khóa học Thống kê Bayes.", 21, GOLD, y=-5.4, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
