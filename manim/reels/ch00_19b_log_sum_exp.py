import json, os
from common import *

class LogSumExpTrick(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.19 (VIDEO 2/2)", "Thủ thuật Log-Sum-Exp:\nChuẩn hóa Trọng số Hậu nghiệm An toàn")
        c = cap("Thủ thuật Log-Sum-Exp: Trừ đi Max trước khi lấy exp()", 28, GOLD)
        self.add(c)

        # S1: Raw log-posteriors: [-1000, -1001, -1003]
        t0 = start_vo("s1")
        b1 = RoundedRectangle(width=7.4, height=1.2, corner_radius=0.16, color=RED, fill_color=CELL, fill_opacity=0.94).move_to([0, 3.3, 0])
        t1 = para("Log-posterior thô:  a = [−1000,  −1001,  −1003]", 23, RED, y=3.3, w=6.9)
        st = para("Nếu gọi thẳng np.exp(a): cả 3 số đều ra 0.0 → tổng = 0.0 → chia chuẩn hóa bị NaN!", 21, WHITE, y=1.9, w=7.6)
        self.play(FadeIn(b1), FadeIn(t1), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Step 1 -> subtract m = max(a) = -1000 -> [0, -1, -3]!
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Bước 1: Trừ đi m = max(a) = −1000 để dịch đỉnh về 0!", 28, GOLD))
        b2 = RoundedRectangle(width=7.4, height=1.2, corner_radius=0.16, color=GOLD, fill_color=CELL, fill_opacity=0.94).move_to([0, 0.5, 0])
        t2 = para("Sau khi trừ max:  a − m = [ 0,  −1,  −3 ]", 24, GOLD, y=0.5, w=6.9)
        a12 = Arrow(b1.get_bottom(), b2.get_top(), buff=0.1, color=GOLD)
        st2 = para("Tất cả giá trị bây giờ đều ≤ 0 và số lớn nhất bằng đúng 0 — KHÔNG BAO GIỜ tràn số!", 21, GOLD, y=1.9, w=7.6)
        self.play(Create(a12), FadeIn(b2), FadeIn(t2), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: Step 2 -> exp([0, -1, -3]) = [1.000, 0.368, 0.050] -> normalize cleanly!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Bước 2: Lấy exp() & Chuẩn hóa → [70.5%, 26.0%, 3.5%]!", 27, GREEN))
        b3 = RoundedRectangle(width=7.4, height=1.2, corner_radius=0.16, color=GREEN, fill_color=CELL, fill_opacity=0.94).move_to([0, -1.6, 0])
        t3 = para("exp(a − m) = [1.000, 0.368, 0.050]  →  p = [0.705, 0.260, 0.035]", 21, GREEN, y=-1.6, w=6.9)
        a23 = Arrow(b2.get_bottom(), b3.get_top(), buff=0.1, color=GREEN)
        st3 = para("Vì nhân cả tử và mẫu với e⁻ᵐ, tỷ lệ xác suất giữ nguyên chính xác 100% đến từng chữ số!", 21, GREEN, y=-2.8, w=7.6)
        self.play(Create(a23), FadeIn(b3), FadeIn(t3), ReplacementTransform(st, st3), run_time=2.5)
        st = st3
        end_vo("s3", t0)

        # S4: Exact Log-Sum-Exp identity
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Đồng nhất thức Log-Sum-Exp tính mẫu số log p(y)", 28, BLUE))
        st4 = para("log(∑ eᵃⁱ) = m + log(∑ eᵃⁱ⁻ᵐ) — cộng xác suất trên thang log mà không rời khỏi miền an toàn!", 21, BLUE, y=-2.8, w=7.6)
        self.play(ReplacementTransform(st, st4), run_time=2.0)
        st = st4
        end_vo("s4", t0)

        # S5: Same trick powers Softmax in Deep Learning!
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Chính thủ thuật này bảo vệ hàm Softmax trong Deep Learning!", 26, GOLD))
        st5 = para("Softmax(z) = exp(z − max(z)) / ∑exp(z − max(z)): chống overflow khi logit lớn cỡ +1000!", 21, GOLD, y=-2.8, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=1.8)
        st = st5
        end_vo("s5", t0)

        # S6: Metropolis-Hastings acceptance on log scale: log(u) < log_p' - log_p
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Tỷ lệ chấp nhận Metropolis cũng tính trên thang Log!", 28, GREEN))
        st6 = para("Thay vì u < p(θ')/p(θ), MCMC kiểm tra log(u) < log p*(θ') − log p*(θ) — chỉ dùng phép trừ!", 21, GREEN, y=-2.8, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Ready-made in SciPy: scipy.special.logsumexp(a)
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Trong Python: Gọi sẵn scipy.special.logsumexp(a)!", 29, BLUE))
        st7 = para("Không cần tự viết lại bằng tay — scipy.special.logsumexp xử lý sẵn mọi trường hợp biên!", 21, BLUE, y=-2.8, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.2, 0])
        form = para("LSE(a) = m + log ∑ exp(aᵢ − m)   với m = max(a)\nChuẩn hóa hậu nghiệm: p = exp(a − LSE(a)) — 100% chống NaN!", 21, GOLD, y=-5.2, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
