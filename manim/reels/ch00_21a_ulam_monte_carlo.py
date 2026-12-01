import json, os
from common import *

class UlamMonteCarloLab(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.21 (VIDEO 1/2)", "Mô phỏng Monte Carlo từ Ulam:\nPhòng thí nghiệm Trực giác Xác suất")
        c = cap("Bài toán Sinh nhật & Monty Hall: Mô phỏng kiểm chứng ngay!", 27, GOLD)
        self.add(c)

        # S1: Birthday paradox curve (n = 1..50, crosses 50% at n = 23!)
        t0 = start_vo("s1")
        axes = Axes(x_range=[0, 50, 10], y_range=[0, 1.1, 0.2], x_length=7.4, y_length=4.0,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.3, 0])
        def bday_p(n):
            p = 1.0
            for k in range(int(n)):
                p *= (365 - k) / 365.0
            return 1.0 - p
        pts = [axes.c2p(n, bday_p(n)) for n in range(1, 51)]
        curve = VMobject(color=BLUE, stroke_width=4.5).set_points_as_corners(pts)
        d23 = Dot(axes.c2p(23, bday_p(23)), radius=0.13, color=GOLD)
        st = para("Nghịch lý Sinh nhật: Chỉ cần 23 người trong phòng, xác suất trùng ngày sinh đã vượt 50.7%!", 21, GOLD, y=-1.5, w=7.6)
        self.play(Create(axes), Create(curve), FadeIn(d23, scale=1.6), FadeIn(st), run_time=2.8)
        end_vo("s1", t0)

        # S2: Why intuition fails (we think of 22 pairs with ME, forgetting C(23,2) = 253 pairs!)
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Trực giác nhầm 22 cặp — thực tế có tới C(23, 2) = 253 cặp!", 27, GREEN))
        st2 = para("Thay vì cãi nhau bằng cảm tính, chạy 10.000 phòng giả lập trong Python mất 0.1 giây ra ngay 50.7%!", 21, GREEN, y=-1.5, w=7.6)
        self.play(ReplacementTransform(st, st2), run_time=2.0)
        st = st2
        end_vo("s2", t0)

        # S3: Monty Hall 3-door problem: Stay (33.3%) vs Switch (66.7%)!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Bài toán Monty Hall: Đổi cửa thắng 66.7%, giữ cửa chỉ 33.3%!", 26, RED))
        box_m = RoundedRectangle(width=7.6, height=1.6, corner_radius=0.2, color=RED, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.2, 0])
        m_txt = para("Nhiều nhà toán học từng tranh cãi gay gắt câu đố 3 cánh cửa Monty Hall!\nMô phỏng 10.000 ván chơi dập tắt mọi tranh cãi: Đổi cửa thắng đúng 2/3!", 21, WHITE, y=-3.2, w=7.1)
        self.play(FadeIn(box_m), FadeIn(m_txt), run_time=2.2)
        end_vo("s3", t0)

        # S4: Stanislaw Ulam (1946) Solitaire story
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("1946: Stanislaw Ulam & John von Neumann khai sinh Monte Carlo", 26, BLUE))
        st4 = para("Khi công thức tổ hợp quá rối rắm, hãy lập trình đúng luật chơi rồi mô phỏng hàng chục nghìn lần!", 21, BLUE, y=-1.5, w=7.6)
        self.play(ReplacementTransform(st, st4), run_time=1.8)
        st = st4
        end_vo("s4", t0)

        # S5: Simulation verifies analytical formulas (bug detector!)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Dùng mô phỏng làm 'máy dò lỗi' cho công thức giải tay!", 28, GOLD))
        st5 = para("Vừa giải xong một công thức xác suất hay hậu nghiệm? Mô phỏng 10.000 lần: lệch nhau là biết ngay có lỗi!", 21, GOLD, y=-1.5, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=1.8)
        st = st5
        end_vo("s5", t0)

        # S6: Exploring sensitivity & edge cases
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Thử nghiệm kịch bản: Điều gì xảy ra khi vi phạm giả định?", 27, GREEN))
        st6 = para("Bạn có thể cố tình bơm ngoại lai hay tương quan vào dữ liệu giả lập để xem thuật toán gãy ở đâu!", 21, GREEN, y=-1.5, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Power analysis by simulation (beats textbook formulas!)
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Tính cỡ mẫu thí nghiệm (Power Analysis) bằng mô phỏng", 27, BLUE))
        st7 = para("Với mô hình phức tạp không có công thức tính n, hãy mô phỏng 500 lần với n = 50, 100, 200 để chọn n!", 21, BLUE, y=-1.5, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.3, 0])
        form = para("Khi trực giác mờ ảo hoặc công thức khó kiểm chứng:\nHãy mô phỏng 10.000 lần với tham số đã biết để nhìn tận mắt sự thật!", 21, GOLD, y=-5.3, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
