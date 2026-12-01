import json, os, math
from common import *

class PdfAreaAboveOne(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.5) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Tại sao PDF f(x) có thể lớn hơn 1? (Ví dụ Uniform(0, 0.2))", 27, GOLD)
        axes = Axes(x_range=[0, 1.2, 0.2], y_range=[0, 6.0, 1.0], x_length=7.4, y_length=4.6,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        self.add(c)

        # S1: Uniform(0, 1) -> height 1.0
        t0 = start_vo("s1")
        rect1 = Polygon(axes.c2p(0, 0), axes.c2p(1, 0), axes.c2p(1, 1), axes.c2p(0, 1), color=BLUE, fill_color=BLUE, fill_opacity=0.55)
        st = para("Uniform(0, 1): đáy rộng 1.0, chiều cao f(x) = 1.0 → diện tích = 1.0 × 1.0 = 1!", 22, WHITE, y=-2.0)
        self.play(Create(axes), FadeIn(rect1), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Compress width to [0, 0.5] -> height jumps to 2.0!
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Nén đáy xuống 0.5 → Chiều cao vọt lên 2.0!", 31, GREEN))
        rect2 = Polygon(axes.c2p(0, 0), axes.c2p(0.5, 0), axes.c2p(0.5, 2), axes.c2p(0, 2), color=GREEN, fill_color=GREEN, fill_opacity=0.55)
        st2 = para("Khi miền thu hẹp còn [0, 0.5], f(x) bắt buộc phải tăng lên 2.0 để 0.5 × 2.0 = 1!", 22, GREEN, y=-2.0)
        self.play(Transform(rect1, rect2), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: Compress width to [0, 0.2] -> height jumps to 5.0!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Nén đáy xuống 0.2 → Chiều cao nhảy vọt lên 5.0!", 31, RED))
        rect5 = Polygon(axes.c2p(0, 0), axes.c2p(0.2, 0), axes.c2p(0.2, 5), axes.c2p(0, 5), color=RED, fill_color=RED, fill_opacity=0.6)
        st3 = para("Uniform(0, 0.2) có PDF f(x) = 5.0 > 1 — hoàn toàn hợp lệ vì 0.2 × 5.0 = 1.0!", 22, RED, y=-2.0)
        self.play(Transform(rect1, rect5), ReplacementTransform(st, st3), run_time=2.5)
        st = st3
        end_vo("s3", t0)

        # S4: Same happens for Normal(0, 0.1) -> peak = 3.99!
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Tương tự với Chuẩn N(0.5, 0.1²): Đỉnh cao tới 3.99!", 28, GOLD))
        norm_c = axes.plot(lambda x: min(5.8, math.exp(-0.5*((x-0.5)/0.1)**2)/(0.1*math.sqrt(2*math.pi))), x_range=[0.05, 0.95], color=GOLD, stroke_width=4.5)
        st4 = para("Ở N(0.5, 0.1²), mật độ tại đỉnh đạt 1/(0.1√2π) ≈ 3.99 — đừng hoảng khi thấy trục tung > 1!", 21, GOLD, y=-2.0)
        self.play(FadeOut(rect1), Create(norm_c), ReplacementTransform(st, st4), run_time=2.5)
        st = st4
        end_vo("s4", t0)

        # S5: Valid PDF rules: f(x) >= 0 and integral = 1
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Hai điều kiện duy nhất của một PDF hợp lệ", 30, BLUE))
        st5 = para("1) Mọi nơi f(x) ≥ 0 (không âm)   |   2) Tổng diện tích ∫ f(x)dx = 1 (không hề giới hạn f(x) ≤ 1!)", 21, BLUE, y=-2.0)
        self.play(ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s5", t0)

        # S6: Positive log-density in MCMC (not an error!)
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Mẹo đọc log-posterior: log f(x) > 0 hoàn toàn bình thường!", 27, GREEN))
        st6 = para("Vì f(x) có thể > 1 nên log f(x) hoàn toàn có thể dương (> 0) khi chạy PyMC hay Stan!", 22, GREEN, y=-2.0)
        self.play(ReplacementTransform(st, st6), run_time=2.0)
        st = st6
        end_vo("s6", t0)

        # S7: Rescaling units changes PDF height
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Đổi đơn vị đo từ mét sang kilômét: PDF nhân lên 1.000 lần!", 27, RED))
        st7 = para("Cùng một phân phối độ dài, đổi đơn vị từ m sang km làm trục hoành co 1.000× nên PDF cao vọt 1.000×!", 21, RED, y=-2.0)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.0, 0])
        form = para("f(x) là MẬT ĐỘ, không phải xác suất!\nf(x) > 1 và log f(x) > 0 hoàn toàn bình thường miễn ∫ f(x)dx = 1.", 22, GOLD, y=-5.0)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
