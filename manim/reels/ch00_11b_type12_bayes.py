import json, os, math
from common import *

def npdf(x, mu, sd):
    return math.exp(-0.5*((x-mu)/sd)**2)/(sd*math.sqrt(2*math.pi))

class Type12VsBayes(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.11 (VIDEO 2/2)", "Sai lầm Loại I, Loại II &\nGóc nhìn Đối sánh Bayes")
        c = cap("Sai lầm Loại I (α), Loại II (β) & Lực kiểm định", 30, GOLD)
        self.add(c)

        # S1: H0 and H1 distributions
        t0 = start_vo("s1")
        axes = Axes(x_range=[-3, 6, 1], y_range=[0, 0.5, 0.1], x_length=7.4, y_length=4.0,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.3, 0])
        c0 = axes.plot(lambda x: npdf(x, 0, 1), x_range=[-2.9, 3.5], color=BLUE, stroke_width=4)
        c1 = axes.plot(lambda x: npdf(x, 2.5, 1), x_range=[-0.5, 5.8], color=GREEN, stroke_width=4)
        st = para("Đường xanh dương là phân phối dưới H₀ (không hiệu ứng); xanh lá là H₁ (có hiệu ứng thật)", 21, WHITE, y=-1.4, w=7.6)
        self.play(Create(axes), Create(c0), Create(c1), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Critical cutoff line -> alpha (RED) and beta (GOLD)
        t0 = start_vo("s2")
        cut = DashedLine(axes.c2p(1.65, 0), axes.c2p(1.65, 0.45), color=RED, stroke_width=4)
        a_alpha = axes.get_area(c0, x_range=[1.65, 3.5], color=RED, opacity=0.6)
        a_beta = axes.get_area(c1, x_range=[-0.5, 1.65], color=GOLD, opacity=0.45)
        st2 = para("Vùng đỏ (α = 5%) là báo động giả Loại I; vùng vàng (β) là bỏ sót hiệu ứng thật Loại II!", 21, RED, y=-1.4, w=7.6)
        self.play(Create(cut), FadeIn(a_alpha), FadeIn(a_beta), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: Power = 1 - beta
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Lực kiểm định (Power) = 1 − β: Khả năng phát hiện H₁", 28, GREEN))
        a_pow = axes.get_area(c1, x_range=[1.65, 5.8], color=GREEN, opacity=0.45)
        st3 = para("Lực kiểm định 1 − β là vùng xanh lá bên phải vạch cắt: mẫu càng lớn, hai chuông càng tách xa!", 21, GREEN, y=-1.4, w=7.6)
        self.play(FadeIn(a_pow), ReplacementTransform(st, st3), run_time=2.2)
        st = st3
        end_vo("s3", t0)

        # S4: 1000 hypotheses table (10% true H1, alpha=5%, power=80%) -> 80 TP vs 45 FP!
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Nghịch lý 1.000 giả thuyết: Tỷ lệ khám phá giả vẫn tới 36%!", 27, GOLD))
        box_m = RoundedRectangle(width=7.6, height=1.8, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.1, 0])
        m_txt = para("100 giả thuyết H₁ đúng → 80 dương tính thật (Power 80%)\n900 giả thuyết H₀ đúng → 45 dương tính giả (α = 5%) → 45/125 = 36% sai!", 21, WHITE, y=-3.1, w=7.1)
        self.play(FadeIn(box_m), FadeIn(m_txt), run_time=2.2)
        end_vo("s4", t0)

        # S5: Bayes directly answers P(H1 | data) and Bayes Factor
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Góc nhìn Bayes: Tính thẳng P(H₁ | dữ liệu) & Bayes Factor", 27, BLUE))
        st5 = para("Bayes không dừng ở bác bỏ H₀ mà trả về toàn bộ phân phối hậu nghiệm cho độ lớn hiệu ứng!", 21, BLUE, y=-1.4, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=1.8)
        st = st5
        end_vo("s5", t0)

        # S6: ROPE (Region of Practical Equivalence)
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Vùng tương đương thực tế ROPE thay thế kiểm định điểm 0", 27, GREEN))
        st6 = para("Thay vì hỏi θ = 0 tuyệt đối, Bayes kiểm tra 95% HDI có nằm trọn ngoài vùng ROPE hay không!", 21, GREEN, y=-1.4, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Sequential stopping without p-hacking penalty
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Cập nhật hậu nghiệm liên tục khi dữ liệu về thêm", 29, GOLD))
        st7 = para("Hậu nghiệm Bayes cho phép cập nhật và theo dõi độ chắc chắn mượt mà mà không vỡ khung!", 21, GOLD, y=-1.4, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.3, 0])
        form = para("Frequentist: Kiểm soát α, β dưới giả thuyết lặp lại\nBayesian: Tính trực tiếp P(θ | Dữ liệu) và độ lớn hiệu ứng!", 22, GOLD, y=-5.3, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
