import json, os
from common import *

class ConditioningSliceBayes(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.13 (VIDEO 2/2)", "Điều kiện hóa (Conditioning):\nCắt lát Bảng Đồng thời ra Định lý Bayes")
        c = cap("Cắt lát & Chuẩn hóa lại = Định lý Bayes!", 32, GOLD)
        self.add(c)

        # S1: Joint table 2x2 again
        t0 = start_vo("s1")
        xs = [-1.4, 1.4]; ys = [2.6, 1.0]
        vals = [["0.30", "0.10"], ["0.15", "0.45"]]
        h_cols = [para("Y = 0", 24, BLUE, x=-1.4, y=3.7, w=2.2), para("Y = 1", 24, BLUE, x=1.4, y=3.7, w=2.2)]
        h_rows = [para("θ = 0", 24, GREEN, x=-3.3, y=2.6, w=1.4), para("θ = 1", 24, GREEN, x=-3.3, y=1.0, w=1.4)]
        cells = []
        for r in range(2):
            row_c = []
            for col in range(2):
                sq = RoundedRectangle(width=2.5, height=1.3, corner_radius=0.14, color=BLUE, fill_color=CELL, fill_opacity=0.94).move_to([xs[col], ys[r], 0])
                tx = Text(vals[r][col], font=FONT, font_size=30, color=WHITE).move_to(sq)
                row_c.append(VGroup(sq, tx))
            cells.append(row_c)
        all_c = VGroup(*[cells[r][k] for r in range(2) for k in range(2)])
        st = para("Bắt đầu từ phân phối đồng thời p(θ, Y) giữa tham số ẩn θ và dữ liệu Y", 22, WHITE, y=-0.6, w=7.6)
        self.play(*[FadeIn(h) for h in h_cols + h_rows], FadeIn(all_c), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Observe Y = 1 -> dim column Y=0, highlight column Y=1!
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Bước 1: Quan sát thấy Y = 1 → Cắt bỏ cột Y = 0!", 29, GOLD))
        st2 = para("Ta chỉ giữ lại cột Y = 1 gồm 0.10 và 0.45 (tổng cột = 0.55)!", 22, GOLD, y=-0.6, w=7.6)
        self.play(
            cells[0][0].animate.set_opacity(0.2), cells[1][0].animate.set_opacity(0.2),
            cells[0][1][0].animate.set_stroke(GOLD, width=5), cells[1][1][0].animate.set_stroke(GOLD, width=5),
            ReplacementTransform(st, st2), run_time=2.5
        )
        st = st2
        end_vo("s2", t0)

        # S3: Renormalize column Y=1 by dividing by 0.55 -> 18.2% and 81.8%!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Bước 2: Chia cho tổng cột 0.55 để tổng lại bằng 1!", 28, GREEN))
        p0_txt = Text("0.10 / 0.55\n= 18.2%", font=FONT, font_size=22, color=GREEN).move_to(cells[0][1][0])
        p1_txt = Text("0.45 / 0.55\n= 81.8%", font=FONT, font_size=22, color=GREEN).move_to(cells[1][1][0])
        st3 = para("Hậu nghiệm P(θ = 1 | Y = 1) = 0.45 / 0.55 = 81.8% — tăng vọt từ tiên nghiệm 60%!", 21, GREEN, y=-0.6, w=7.6)
        self.play(
            ReplacementTransform(cells[0][1][1], p0_txt),
            ReplacementTransform(cells[1][1][1], p1_txt),
            ReplacementTransform(st, st3), run_time=2.5
        )
        st = st3
        end_vo("s3", t0)

        # S4: Product rule p(theta, y) = p(y|theta)*p(theta) = p(theta|y)*p(y)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Quy tắc nhân sinh ra Định lý Bayes trong 1 dòng!", 29, BLUE))
        box_b = RoundedRectangle(width=7.6, height=1.7, corner_radius=0.2, color=BLUE, fill_color=CELL, fill_opacity=0.92).move_to([0, -2.8, 0])
        b_txt = para("p(θ, y) = p(y | θ)·p(θ) = p(θ | y)·p(y)\n⇒  p(θ | y) = p(y | θ)·p(θ) / p(y)  (Cắt lát & Chia tổng lát!)", 21, WHITE, y=-2.8, w=7.1)
        self.play(FadeIn(box_b), FadeIn(b_txt), run_time=2.0)
        end_vo("s4", t0)

        # S5: Continuous 2D slice analogy
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Trong không gian liên tục: Cắt một lát dao qua ngọn đồi", 27, GOLD))
        st5 = para("Cố định y = y_obs giống như dùng dao cắt ngang mặt đồng thời 3D rồi phóng to lát cắt thành diện tích 1!", 21, GOLD, y=-0.6, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s5", t0)

        # S6: Chain rule for 3+ variables p(A, B, C)
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Quy tắc dây chuyền cho nhiều biến: p(A,B,C) = p(A)p(B|A)p(C|A,B)", 26, GREEN))
        st6 = para("Mọi mô hình Bayes phân cấp hay mạng Bayes đều là tích các xác suất có điều kiện nối tiếp nhau!", 21, GREEN, y=-0.6, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Conditioning can flip dependence (Simpson's / Collider)
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Lưu ý: Điều kiện hóa có thể tạo hoặc xóa tương quan!", 28, RED))
        st7 = para("Biết thêm dữ liệu không chỉ cập nhật xác suất mà còn thay đổi mối liên hệ giữa các biến còn lại!", 21, RED, y=-0.6, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.3, 0])
        form = para("Conditioning = Cắt đúng lát dữ liệu đã thấy + Chia cho tổng lát!\nMọi suy diễn Bayes đều là thao tác hình học trên phân phối đồng thời.", 21, GOLD, y=-5.3, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
