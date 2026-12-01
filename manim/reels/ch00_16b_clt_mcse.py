import json, os, math
from common import *

def npdf(x, mu, sd):
    return math.exp(-0.5*((x-mu)/sd)**2)/(sd*math.sqrt(2*math.pi))

class CltMcseError(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.16 (VIDEO 2/2)", "CLT & Sai số chuẩn Monte Carlo:\nCần bao nhiêu mẫu MCMC là đủ?")
        c = cap("CLT đo độ dao động của X̄ₙ theo tỷ lệ σ / √n", 30, GOLD)
        self.add(c)

        # S1: Distribution of sample mean for n = 4, n = 16, n = 64
        t0 = start_vo("s1")
        axes = Axes(x_range=[-3, 3, 1], y_range=[0, 3.6, 1], x_length=7.4, y_length=4.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.2, 0])
        c4 = axes.plot(lambda x: min(3.5, npdf(x, 0, 1.0/2)), x_range=[-2.9, 2.9], color=BLUE, stroke_width=4)
        st = para("n = 4: Độ lệch chuẩn của trung bình mẫu là σ / √4 = σ / 2 (chuông xanh dương rộng)", 21, WHITE, y=-1.6, w=7.6)
        self.play(Create(axes), Create(c4), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: n = 16 -> width halves!
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Tăng mẫu gấp 4 (n = 16): Sai số chuẩn giảm đúng một nửa!", 27, GREEN))
        c16 = axes.plot(lambda x: min(3.5, npdf(x, 0, 1.0/4)), x_range=[-2.9, 2.9], color=GREEN, stroke_width=4.5)
        st2 = para("n = 16: SE = σ / √16 = σ / 4 — chuông xanh lá hẹp đi 2 lần và cao vọt gấp đôi!", 21, GREEN, y=-1.6, w=7.6)
        self.play(Create(c16), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: n = 64 -> width quarters!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Tăng mẫu gấp 16 (n = 64): Chuông vàng cực sắc nét!", 28, GOLD))
        c64 = axes.plot(lambda x: min(3.5, npdf(x, 0, 1.0/8)), x_range=[-2.9, 2.9], color=GOLD, stroke_width=4.5)
        st3 = para("n = 64: SE = σ / 8 — quy luật √n đòi hỏi tăng cỡ mẫu 100× để giảm sai số 10×!", 21, GOLD, y=-1.6, w=7.6)
        self.play(Create(c64), ReplacementTransform(st, st3), run_time=2.5)
        st = st3
        end_vo("s3", t0)

        # S4: MCSE formula in MCMC: SD / sqrt(ESS)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Sai số chuẩn Monte Carlo (MCSE) = SD_post / √ESS", 28, BLUE))
        box_m = RoundedRectangle(width=7.6, height=1.6, corner_radius=0.2, color=BLUE, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.3, 0])
        m_txt = para("Vì các mẫu MCMC tự tương quan nhau, ta thay N bằng Cỡ mẫu hiệu dụng ESS!\nESS = 1.000 cho MCSE ≈ 3% của độ lệch chuẩn hậu nghiệm.", 21, WHITE, y=-3.3, w=7.1)
        self.play(FadeIn(box_m), FadeIn(m_txt), run_time=2.0)
        end_vo("s4", t0)

        # S5: Distinguish LLN (where it goes) vs CLT (how fast & what shape)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Phân biệt LLN vs CLT trong 1 câu ngắn gọn", 30, GREEN))
        st5 = para("LLN cho biết X̄ₙ đi về ĐÂU (tới μ); còn CLT cho biết nó dao động HÌNH GÌ (Chuẩn) và NHANH CỠ NÀO (1/√n)!", 21, GREEN, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s5", t0)

        # S6: CLT requires finite variance (fails for Cauchy!)
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Điều kiện CLT: Phương sai σ² phải hữu hạn!", 29, RED))
        st6 = para("Nếu phân phối gốc có đuôi quá nặng (σ² = ∞), CLT cổ điển không áp dụng được!", 21, RED, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Reading ArviZ summary table: always check mcse_mean & ess_bulk
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Thực hành ArviZ: Kiểm tra cột mcse_mean & ess_bulk", 28, GOLD))
        st7 = para("Khi thấy ESS > 400 và MCSE rất nhỏ so với SD hậu nghiệm, ước lượng MCMC đã đủ chuẩn để báo cáo!", 21, GOLD, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.4, 0])
        form = para("CLT: X̄ₙ ≈ N(μ, σ²/n)   |   MCSE = SD_post / √ESS\nMuốn giảm sai số đi k lần, cần tăng cỡ mẫu hiệu dụng lên k² lần!", 21, GOLD, y=-5.4, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
