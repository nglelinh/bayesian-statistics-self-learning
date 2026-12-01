import json, os, math
from common import *

def log_post(x):
    return -0.6 * (x - 1.5)**2 + 1.8

class GradientMapAscent(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.5) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Giải tích: Đạo hàm, Gradient & Tìm cực đại MAP", 30, GOLD)
        axes = Axes(x_range=[-2, 5, 1], y_range=[-2, 3, 1], x_length=7.4, y_length=4.5,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        self.add(c)

        # S1: Log-posterior curve & moving tangent line
        t0 = start_vo("s1")
        curve = axes.plot(log_post, x_range=[-1.2, 4.2], color=BLUE, stroke_width=4.5)
        x_tr = ValueTracker(-0.8)
        dot = always_redraw(lambda: Dot(axes.c2p(x_tr.get_value(), log_post(x_tr.get_value())), radius=0.12, color=RED))
        tang = always_redraw(lambda: Line(
            axes.c2p(x_tr.get_value()-0.8, log_post(x_tr.get_value()) - 0.8*(-1.2*(x_tr.get_value()-1.5))),
            axes.c2p(x_tr.get_value()+0.8, log_post(x_tr.get_value()) + 0.8*(-1.2*(x_tr.get_value()-1.5))),
            color=GOLD, stroke_width=4
        ))
        st = para("Độ dốc tiếp tuyến vàng chính là đạo hàm f'(θ): dương khi đi lên, bằng 0 tại đỉnh!", 22, WHITE, y=-2.0)
        self.play(Create(axes), Create(curve), FadeIn(dot), Create(tang), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Gradient Ascent climbing to MAP = 1.5
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Leo đồi Gradient Ascent: θ_mới = θ_cũ + η·∇log p(θ|y)", 27, GREEN))
        st2 = para("Từ θ = −0.8 có độ dốc dương, ta bước lên theo hướng gradient tới đúng đỉnh MAP θ = 1.5!", 22, GREEN, y=-2.0)
        self.play(x_tr.animate.set_value(1.5), ReplacementTransform(st, st2), run_time=3.2, rate_func=smooth)
        st = st2
        end_vo("s2", t0)

        # S3: Curvature (second derivative / Hessian) -> Laplace width!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Đạo hàm bậc hai f''(θ) đo độ cong tại đỉnh MAP!", 30, RED))
        st3 = para("Đỉnh càng nhọn (|f''| càng lớn) thì bất định hậu nghiệm càng hẹp — đây là nền tảng xấp xỉ Laplace!", 21, RED, y=-2.0)
        self.play(ReplacementTransform(st, st3), run_time=2.0)
        st = st3
        end_vo("s3", t0)

        # S4: Chain rule & Autodiff in PyMC/JAX
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Quy tắc dây chuyền (Chain Rule) & Autodiff tự động", 29, BLUE))
        st4 = para("Mô hình có 1.000 tham số vẫn tính được gradient chính xác trong một lượt nhờ lan truyền ngược!", 22, BLUE, y=-2.0)
        self.play(ReplacementTransform(st, st4), run_time=2.0)
        st = st4
        end_vo("s4", t0)

        # S5: HMC uses gradient like gravity on a skatepark!
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("HMC dùng Gradient làm lực đẩy trượt dọc đường cong!", 28, GOLD))
        st5 = para("Thay vì bước mò mẫm, HMC lấy gradient −∇log p(θ|y) làm gia tốc giúp trượt rất xa trong 1 bước!", 21, GOLD, y=-2.0)
        self.play(ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s5", t0)

        # S6: Pitfall of step size eta too large
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Cảnh báo bước nhảy η quá lớn: Dao động & Phân kỳ!", 29, RED))
        st6 = para("Nếu tốc độ học η quá lớn, điểm đỏ nhảy vọt qua đỉnh và văng ra vô cực!", 22, RED, y=-2.0)
        self.play(x_tr.animate.set_value(2.9), ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Local optimum vs global optimum
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Đa đỉnh: Đạo hàm = 0 chưa chắc là cực đại toàn cục", 29, BLUE))
        st7 = para("Với hậu nghiệm đa đỉnh (mô hình hỗn hợp), cần khởi tạo nhiều chuỗi ở nhiều vị trí khác nhau!", 22, BLUE, y=-2.0)
        self.play(x_tr.animate.set_value(1.5), ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.0, 0])
        form = para("MAP: ∇log p(θ|y) = 0   |   Độ cong H = −∇²log p(θ|y)\nĐạo hàm là la bàn chỉ đường cho cả MAP, Laplace, VI và HMC!", 22, GOLD, y=-5.0)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
