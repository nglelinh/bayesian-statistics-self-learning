import json, os, math
from common import *

class IntegralToMcmc(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.5) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Giải tích: Từ Tích phân chuẩn hóa đến MCMC & VI", 29, GOLD)
        axes = Axes(x_range=[0, 6, 1], y_range=[0, 1.2, 0.3], x_length=7.4, y_length=4.4,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        self.add(c)

        # S1: Unnormalized curve f(x)
        t0 = start_vo("s1")
        f = lambda x: 0.95 * math.exp(-0.5 * ((x - 3.0) / 0.85)**2)
        curve = axes.plot(f, x_range=[0.2, 5.8], color=BLUE, stroke_width=4.5)
        st = para("Tích phân định nghĩa chính là DIỆN TÍCH bên dưới đường cong từ a đến b!", 22, WHITE, y=-2.0)
        self.play(Create(axes), Create(curve), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Riemann rectangles n=6 vs n=24
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Tổng Riemann: Chia mảnh hẹp dần để xấp xỉ diện tích", 29, GREEN))
        rects6 = axes.get_riemann_rectangles(curve, x_range=[0.5, 5.5], dx=0.8, color=GREEN, fill_opacity=0.45)
        st2 = para("Với 6 hình chữ nhật bề rộng dx = 0.8, diện tích xấp xỉ còn thô ở các bậc thang...", 22, GREEN, y=-2.0)
        self.play(FadeIn(rects6), ReplacementTransform(st, st2), run_time=2.2)
        st = st2
        rects24 = axes.get_riemann_rectangles(curve, x_range=[0.5, 5.5], dx=0.2, color=GOLD, fill_opacity=0.55)
        st3 = para("Thu hẹp dx xuống 0.2: các bậc thang mịn dần và tiến sát diện tích thực Z = ∫ p(y|θ)p(θ)dθ!", 22, GOLD, y=-2.0)
        self.play(Transform(rects6, rects24), ReplacementTransform(st, st3), run_time=2.5)
        st = st3
        end_vo("s2", t0)

        # S3: Why normalizing constant p(y) is hard in high dimensions
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Mẫu số Bayes p(y) = ∫ p(y|θ)p(θ)dθ: Nút thắt lớn nhất!", 28, RED))
        st4 = para("Với 1 tham số, chia lưới mất 1 mili-giây; nhưng với 50 tham số, chia 100 ô/chiều cần 10¹⁰⁰ ô!", 21, RED, y=-2.0)
        self.play(ReplacementTransform(st, st4), run_time=2.0)
        st = st4
        end_vo("s3", t0)

        # S4: MCMC avoids computing Z! (Ratio cancels Z)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("MCMC né tích phân: Lập tỷ số p*(θ') / p*(θ) triệt tiêu Z!", 27, BLUE))
        st5 = para("Thuật toán Metropolis & HMC chỉ cần tỷ số mật độ — hằng số Z tự động triệt tiêu ở tử và mẫu!", 22, BLUE, y=-2.0)
        self.play(ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s4", t0)

        # S5: Variational Inference turns Integration into Optimization!
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Variational Inference: Biến Tích phân thành Tối ưu hóa", 28, GREEN))
        st6 = para("VI chọn một họ phân phối đơn giản q(θ) rồi dùng đạo hàm kéo q(θ) lại gần hậu nghiệm thực!", 22, GREEN, y=-2.0)
        self.play(ReplacementTransform(st, st6), run_time=2.0)
        st = st6
        end_vo("s5", t0)

        # S6: Marginalization = Integrating out nuisance parameters
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Biên hóa (Marginalization): Tích phân gộp tham số nhiễu", 28, GOLD))
        st7 = para("Khi muốn biết riêng phân phối của μ mà không quan tâm σ, ta chỉ việc bỏ cột σ khỏi bảng mẫu MCMC!", 21, GOLD, y=-2.0)
        self.play(ReplacementTransform(st, st7), run_time=2.0)
        st = st7
        end_vo("s6", t0)

        # S7: Improper integrals & normalization check
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Tích phân suy rộng phải hữu hạn mới chuẩn hóa được!", 29, RED))
        st8 = para("Nếu đặt tiên nghiệm phẳng đều trên (−∞, +∞), tích phân bằng ∞ — hãy luôn dùng prior riêng thực!", 21, RED, y=-2.0)
        self.play(ReplacementTransform(st, st8), run_time=1.8)
        st = st8
        end_vo("s7", t0)

        # S8: Closing summary
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.0, 0])
        form = para("Đạo hàm → Tìm cực đại (MAP) & Chỉ hướng (HMC, VI)\nTích phân → Tính xác suất, Biên hóa & Bằng chứng Bayes!", 22, GOLD, y=-5.0)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
