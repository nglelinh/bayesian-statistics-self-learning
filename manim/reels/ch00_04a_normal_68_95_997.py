import json, os, math
from common import *

def norm_pdf(x, mu, sd):
    return math.exp(-0.5 * ((x - mu) / sd) ** 2) / (sd * math.sqrt(2 * math.pi))

class NormalCurveParameters(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 2.2) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Phân phối Normal: Tham số μ, σ & Quy tắc 68–95–99.7", 30, GOLD)
        axes = Axes(x_range=[-5, 5, 1], y_range=[0, 0.85, 0.2], x_length=7.4, y_length=4.5,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        self.add(c)

        # S1: Standard normal N(0, 1)
        t0 = start_vo("s1")
        curve = axes.plot(lambda x: norm_pdf(x, 0, 1), x_range=[-4.8, 4.8], color=BLUE, stroke_width=4.5)
        st = para("Đường cong Chuẩn chuẩn N(0, 1): đối xứng hoàn hảo quanh tâm μ = 0", 23, WHITE, y=-2.0)
        self.play(Create(axes), Create(curve), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Shift mu -> translates curve left/right
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Trượt trung bình μ: tịnh tiến cả đường cong", 32, GREEN))
        curve_r = axes.plot(lambda x: norm_pdf(x, 1.8, 1), x_range=[-4.8, 4.8], color=GREEN, stroke_width=4.5)
        st2 = para("Khi μ đổi từ 0 sang +1.8, hình dáng không đổi — cả chuông trượt sang phải!", 23, GREEN, y=-2.0)
        self.play(Transform(curve, curve_r), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        self.wait(1.0)
        curve_0 = axes.plot(lambda x: norm_pdf(x, 0, 1), x_range=[-4.8, 4.8], color=BLUE, stroke_width=4.5)
        self.play(Transform(curve, curve_0), run_time=1.8)
        end_vo("s2", t0)

        # S3: Change sigma -> narrower or wider
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Đổi độ lệch chuẩn σ: nhọn cao hay trải rộng?", 31, RED))
        curve_narrow = axes.plot(lambda x: norm_pdf(x, 0, 0.55), x_range=[-4.8, 4.8], color=RED, stroke_width=4.5)
        st3 = para("σ giảm xuống 0.55: chuông thắt hẹp và vọt cao lên để giữ diện tích bằng 1!", 23, RED, y=-2.0)
        self.play(Transform(curve, curve_narrow), ReplacementTransform(st, st3), run_time=2.5)
        st = st3
        self.wait(1.0)
        curve_back = axes.plot(lambda x: norm_pdf(x, 0, 1), x_range=[-4.8, 4.8], color=BLUE, stroke_width=4.5)
        self.play(Transform(curve, curve_back), run_time=1.8)
        end_vo("s3", t0)

        # S4: 68 - 95 - 99.7 rule
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Quy tắc vàng 68% – 95% – 99.7%", 32, GOLD))
        a1 = axes.get_area(curve_back, x_range=[-1, 1], color=GOLD, opacity=0.55)
        st4 = para("Trong phạm vi μ ± 1σ chứa 68.3% dữ liệu...", 23, GOLD, y=-2.0)
        self.play(FadeIn(a1), ReplacementTransform(st, st4), run_time=2.0)
        st = st4
        a2 = axes.get_area(curve_back, x_range=[-2, 2], color=BLUE, opacity=0.32)
        st5 = para("Mở rộng ra μ ± 2σ chứa 95.4% dữ liệu; và μ ± 3σ chứa 99.7%!", 23, BLUE, y=-2.0)
        self.play(FadeIn(a2), ReplacementTransform(st, st5), run_time=2.2)
        st = st5
        end_vo("s4", t0)

        # S5: Normal-Normal precision addition
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Cập nhật Bayes: Cộng độ chính xác (Precision)", 30, GREEN))
        box_ex = RoundedRectangle(width=7.6, height=1.7, corner_radius=0.2, color=GREEN, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.5, 0])
        ex_txt = para("Prior: μ₀ = 100 (σ₀ = 10 → τ₀ = 0.01)  |  Dữ liệu: x̄ = 120 (τ_data = 0.04)\nHậu nghiệm: τ_post = 0.01 + 0.04 = 0.05 → μ_post = (0.01·100 + 0.04·120)/0.05 = 116", 21, WHITE, y=-3.5)
        self.play(FadeIn(box_ex), FadeIn(ex_txt), run_time=2.2)
        end_vo("s5", t0)


        # S7: Sensor reaction time worked example
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Ví dụ cảm biến: Độ chính xác cộng dồn qua từng lần đo", 28, GOLD))
        st7 = para("Mỗi lần đo mới bổ sung thêm độ chính xác 1/σ², kéo phương sai hậu nghiệm ngày càng nhỏ!", 22, GOLD, y=-2.0)
        self.play(ReplacementTransform(st, st7), run_time=2.0)
        st = st7
        end_vo("s7", t0)

        # S8: Maximum Entropy principle
        t0 = start_vo("s8")
        c = swap_cap(self, c, cap("Entropy cực đại: Ít giả định thừa nhất khi chỉ biết μ và σ", 28, BLUE))
        st8 = para("Trong mọi phân phối có cùng trung bình μ và phương sai σ², Normal là phân phối khiêm tốn nhất!", 22, BLUE, y=-2.0)
        self.play(ReplacementTransform(st, st8), run_time=1.8)
        st = st8
        end_vo("s8", t0)

        # S6: Formula lock-in
        t0 = start_vo("s6")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.5, 0])
        form = para("N(μ, σ²): 68% trong ±1σ, 95% trong ±2σ, 99.7% trong ±3σ\nĐộ chính xác τ = 1/σ² cộng tuyến tính khi cập nhật Bayes!", 22, GOLD, y=-5.5)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s6", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
