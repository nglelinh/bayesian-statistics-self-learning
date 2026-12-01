import json, os
from common import *

class UnderflowDisaster(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.19 (VIDEO 1/2)", "Thảm họa Underflow 0.0 / 0.0 = NaN\nTrong Tính toán Xác suất 64-bit")
        c = cap("Tại sao nhân 1.000 xác suất làm sập máy tính?", 30, GOLD)
        self.add(c)

        # S1: Product of probabilities 0.1^n shrinks toward 10^-308 IEEE 754 cliff
        t0 = start_vo("s1")
        axes = Axes(x_range=[0, 400, 100], y_range=[-350, 0, 100], x_length=7.4, y_length=4.0,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.3, 0])
        cliff = DashedLine(axes.c2p(0, -308), axes.c2p(400, -308), color=RED, stroke_width=3.5)
        line_p = axes.plot(lambda n: -n, x_range=[0, 308], color=BLUE, stroke_width=4.5)
        st = para("Mỗi dữ liệu thêm vào nhân thêm p = 0.1: ở n = 308, tích tụt chạm đáy IEEE 754 (~10⁻³⁰⁸)!", 21, WHITE, y=-1.5, w=7.6)
        self.play(Create(axes), Create(cliff), Create(line_p), FadeIn(st), run_time=2.8)
        end_vo("s1", t0)

        # S2: Past n = 324 -> exact 0.0!
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Vượt ngưỡng 10⁻³²⁴: Máy tính làm tròn thành đúng 0.0!", 28, RED))
        crash = Dot(axes.c2p(324, -324), radius=0.16, color=RED)
        st2 = para("Trên giấy 0.1¹⁰⁰⁰ > 0 rõ ràng, nhưng trong float64 máy tính trả về đúng 0.0 (Underflow)!", 21, RED, y=-1.5, w=7.6)
        self.play(FadeIn(crash, scale=1.8), ReplacementTransform(st, st2), run_time=2.0)
        st = st2
        end_vo("s2", t0)

        # S3: Bayes ratio 0.0 / 0.0 = NaN!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Tử số = 0.0 và Mẫu số = 0.0 → Hậu nghiệm vỡ thành NaN!", 27, RED))
        box_n = RoundedRectangle(width=7.6, height=1.5, corner_radius=0.2, color=RED, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.2, 0])
        n_txt = para("p(θ | y) = [p(y|θ)·p(θ)] / ∑[p(y|θ)·p(θ)]  =  0.0 / 0.0  =  NaN!\nToàn bộ chuỗi MCMC hay Grid Approximation sập ngay lập tức!", 21, WHITE, y=-3.2, w=7.1)
        self.play(FadeIn(box_n), FadeIn(n_txt), run_time=2.0)
        end_vo("s3", t0)

        # S4: Opposite danger: Overflow (> 10^308 -> inf!)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Ngược lại: Giai thừa 171! hay exp(710) tràn thành +inf!", 28, GOLD))
        st4 = para("Tổ hợp C(1000, 500) hay hàm Gamma(200) vượt 10³⁰⁸ → tràn thành inf → inf/inf cũng ra NaN!", 21, GOLD, y=-1.5, w=7.6)
        self.play(ReplacementTransform(st, st4), run_time=2.0)
        st = st4
        end_vo("s4", t0)

        # S5: Log scale rescues both! log(10^-1000) = -2302.58!
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Giải cứu bằng Thang Log: log(10⁻¹⁰⁰⁰) = −2302.58 cực an toàn!", 26, GREEN))
        st5 = para("Trên thang logarit, số 10⁻¹⁰⁰⁰ chỉ là −2302.58 — nằm gọn gàng ở giữa miền float64!", 21, GREEN, y=-1.5, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s5", t0)

        # S6: Product becomes Sum: log(∏ p_i) = ∑ log(p_i)!
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Phép nhân xác suất biến thành Phép cộng Log-likelihood!", 28, BLUE))
        st6 = para("Thay vì nhân 1.000 số nhỏ, ta cộng 1.000 số log_prob: nhanh hơn, chính xác hơn và không bao giờ mất dấu!", 21, BLUE, y=-1.5, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Always use scipy.stats.*.logpdf / logpmf!
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Mẹo Python: Luôn gọi .logpdf() thay vì np.log(.pdf())!", 28, GOLD))
        st7 = para("Gọi np.log(pdf) vẫn bị underflow thành log(0) = −inf trước khi lấy log; .logpdf() tính thẳng trên thang log!", 21, GOLD, y=-1.5, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.3, 0])
        form = para("log p(θ | y) = ∑ log p(yᵢ | θ) + log p(θ) − const\nMọi phần mềm Bayes (PyMC, Stan) đều sống 100% trên thang Log!", 21, GOLD, y=-5.3, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
