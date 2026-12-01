import json, os, math
import numpy as np
from common import *

def npdf(x, mu, sd):
    return math.exp(-0.5*((x-mu)/sd)**2)/(sd*math.sqrt(2*math.pi))

class SdVsSeSampling(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.17 (VIDEO 1/2)", "Phân phối Lấy mẫu &\nĐộ lệch chuẩn (SD) vs Sai số chuẩn (SE)")
        c = cap("SD (Độ phân tán dữ liệu) vs SE (Bất định ước lượng)", 28, GOLD)
        self.add(c)

        # S1: Population distribution (wide, SD = 15)
        t0 = start_vo("s1")
        axes = Axes(x_range=[40, 160, 20], y_range=[0, 0.16, 0.04], x_length=7.4, y_length=4.2,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.2, 0])
        pop_c = axes.plot(lambda x: npdf(x, 100, 15), x_range=[45, 155], color=BLUE, stroke_width=4)
        st = para("Quần thể điểm IQ: μ = 100, SD = 15 (đường xanh rộng đo sự đa dạng giữa các cá nhân)", 21, WHITE, y=-1.6, w=7.6)
        self.play(Create(axes), Create(pop_c), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Sampling distribution of sample mean (n = 25 -> SE = 15/5 = 3!)
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Lấy mẫu n = 25: SE = SD / √25 = 15 / 5 = 3.0!", 29, GOLD))
        se_c = axes.plot(lambda x: min(0.155, npdf(x, 100, 3.0)), x_range=[80, 120], color=GOLD, stroke_width=4.5)
        st2 = para("Phân phối của trung bình mẫu X̄₂₅ (vàng) hẹp hơn gấp 5 lần so với dữ liệu gốc!", 21, GOLD, y=-1.6, w=7.6)
        self.play(Create(se_c), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: Increase n = 100 -> SD stays 15, SE drops to 1.5!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Tăng cỡ mẫu n = 100: SD vẫn là 15, chỉ SE tụt xuống 1.5!", 27, GREEN))
        st3 = para("Cỡ mẫu lớn KHÔNG làm con người bớt khác biệt nhau (SD không đổi), chỉ giúp ta biết μ chính xác hơn!", 21, GREEN, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st3), run_time=2.0)
        st = st3
        end_vo("s3", t0)

        # S4: Classic paper mistake: plotting Error Bars with SE instead of SD
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Cảnh báo đọc báo cáo khoa học: Thanh sai số là SD hay SE?", 26, RED))
        box_m = RoundedRectangle(width=7.6, height=1.5, corner_radius=0.2, color=RED, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.3, 0])
        m_txt = para("Nhiều biểu đồ vẽ thanh ±SE trông rất nhỏ để tạo cảm giác dữ liệu 'ít nhiễu',\ntrong khi độ phân tán thật giữa các đối tượng (SD) lớn gấp √n lần!", 21, WHITE, y=-3.3, w=7.1)
        self.play(FadeIn(box_m), FadeIn(m_txt), run_time=2.0)
        end_vo("s4", t0)

        # S5: Sampling distribution for proportions: SE = sqrt(p(1-p)/n)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Với tỷ lệ mẫu p̂: Sai số chuẩn SE = √(p(1−p) / n)", 28, BLUE))
        st5 = para("Khảo sát n = 400 người với p̂ = 0.5 cho SE = √(0.25/400) = 2.5% → biên sai số ±5%!", 21, BLUE, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=1.8)
        st = st5
        end_vo("s5", t0)

        # S6: Bootstrap: estimate SE by resampling without formulas!
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Khi không có công thức SE: Dùng Bootstrap lấy mẫu lặp!", 27, GOLD))
        st6 = para("Rút mẫu có hoàn lại 1.000 lần từ chính tập dữ liệu ta có → độ lệch chuẩn của 1.000 ước lượng là SE!", 21, GOLD, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Bayesian Posterior SD vs Frequentist SE
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Trong Bayes: Posterior SD đo trực tiếp bất định tham số θ", 27, GREEN))
        st7 = para("Với cỡ mẫu lớn và tiên nghiệm yếu, Posterior SD của Bayes xấp xỉ đúng bằng SE cổ điển!", 21, GREEN, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.4, 0])
        form = para("SD = độ phân tán của dữ liệu (không giảm khi n tăng)\nSE = SD / √n = độ bất định của trung bình mẫu (giảm theo 1/√n)!", 21, GOLD, y=-5.4, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
