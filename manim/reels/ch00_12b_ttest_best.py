import json, os
from common import *

class TtestRobustBest(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.12 (VIDEO 2/2)", "Các dạng T-test cổ điển &\nMô hình Bayes Bền vững (BEST)")
        c = cap("Phân biệt 3 dạng T-test & Hồi quy bền vững Student-t", 29, GOLD)
        self.add(c)

        # S1: Three types of t-test cards
        t0 = start_vo("s1")
        b1 = RoundedRectangle(width=7.4, height=1.2, corner_radius=0.16, color=BLUE, fill_color=CELL, fill_opacity=0.92).move_to([0, 3.3, 0])
        t1 = para("1. One-sample t-test: So sánh 1 nhóm với mốc μ₀ cho trước", 22, BLUE, y=3.3, w=6.9)
        b2 = RoundedRectangle(width=7.4, height=1.2, corner_radius=0.16, color=GREEN, fill_color=CELL, fill_opacity=0.92).move_to([0, 1.8, 0])
        t2 = para("2. Two-sample (Welch) t-test: So sánh 2 nhóm độc lập A vs B", 22, GREEN, y=1.8, w=6.9)
        b3 = RoundedRectangle(width=7.4, height=1.2, corner_radius=0.16, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, 0.3, 0])
        t3 = para("3. Paired t-test: So sánh Trước vs Sau trên cùng đối tượng", 22, GOLD, y=0.3, w=6.9)
        st = para("Chọn đúng dạng t-test dựa vào cấu trúc thí nghiệm độc lập hay ghép cặp!", 22, WHITE, y=-1.1, w=7.6)
        self.play(FadeIn(b1), FadeIn(t1), FadeIn(b2), FadeIn(t2), FadeIn(b3), FadeIn(t3), FadeIn(st), run_time=2.8)
        end_vo("s1", t0)

        # S2: Always prefer Welch over Student equal-variance t-test
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Mẹo thực hành: Luôn ưu tiên Welch t-test cho 2 nhóm!", 29, GREEN))
        st2 = para("Welch t-test không ép hai nhóm phải có cùng phương sai σ₁ = σ₂ — an toàn hơn mặc định!", 21, GREEN, y=-1.1, w=7.6)
        self.play(b2.animate.set_stroke(GREEN, width=5), ReplacementTransform(st, st2), run_time=2.0)
        st = st2
        end_vo("s2", t0)

        # S3: Outliers break classical Normal/t-test!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Điểm yếu của T-test: Chỉ 1 ngoại lai phá hỏng cả s và p!", 28, RED))
        st3 = para("Một giá trị bất thường làm s phình to → thống kê t sụp xuống → bỏ sót hiệu ứng thật!", 21, RED, y=-1.1, w=7.6)
        self.play(ReplacementTransform(st, st3), run_time=2.0)
        st = st3
        end_vo("s3", t0)

        # S4: Kruschke BEST (Bayesian Estimation Supersedes the t-Test)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Giải pháp Bayes: BEST (Kruschke 2013) dùng Likelihood t", 28, GOLD))
        box_b = RoundedRectangle(width=7.6, height=1.8, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -2.9, 0])
        b_txt = para("Nhóm 1: y₁ ~ Student-t(ν, μ₁, σ₁)   |   Nhóm 2: y₂ ~ Student-t(ν, μ₂, σ₂)\nTự động học bậc tự do ν từ dữ liệu để kháng ngoại lai!", 21, WHITE, y=-2.9, w=7.1)
        self.play(FadeIn(box_b), FadeIn(b_txt), run_time=2.0)
        end_vo("s4", t0)

        # S5: Rich outputs of BEST: diff of means, diff of SDs, Cohen's d
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("BEST trả về trọn vẹn 3 phân phối hậu nghiệm cùng lúc!", 28, BLUE))
        st5 = para("Đọc trực tiếp: chênh lệch trung bình (μ₁−μ₂), chênh lệch SD (σ₁−σ₂) và Effect Size d!", 21, BLUE, y=-1.1, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=1.8)
        st = st5
        end_vo("s5", t0)

        # S6: Normality & Independence checks
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Kiểm tra giả định: Độc lập quan trọng hơn Chuẩn!", 29, RED))
        st6 = para("Nhờ CLT, t-test chịu được lệch nhẹ khi n lớn — nhưng sụp đổ hoàn toàn nếu mẫu phụ thuộc nhau!", 21, RED, y=-1.1, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Worked example comparison
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Đọc kết quả: 95% HDI của (μ₁ − μ₂) có chứa 0 không?", 28, GREEN))
        st7 = para("Nếu 95% HDI của hiệu hai trung bình nằm hoàn toàn trên 0, ta có bằng chứng trực tiếp μ₁ > μ₂!", 21, GREEN, y=-1.1, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing summary
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.3, 0])
        form = para("T-test cổ điển → 1 con số p-value dễ vỡ trước ngoại lai\nBayes BEST (Student-t) → Bền vững & trọn phân phối hiệu số!", 22, GOLD, y=-5.3, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
