import json, os
from common import *

class MatrixLinearTransform(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.5) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Đại số Tuyến tính: Ma trận là Phép biến đổi Không gian", 29, GOLD)
        self.add(c)

        # S1: Basis vectors i-hat and j-hat on 2D grid
        t0 = start_vo("s1")
        plane = NumberPlane(x_range=[-4, 4, 1], y_range=[-3, 3, 1], x_length=7.0, y_length=5.2,
                            background_line_style={"stroke_color": DIM, "stroke_opacity": 0.35}).move_to([0, 1.0, 0])
        ctr = plane.get_center()
        i_vec = Arrow(ctr, ctr + RIGHT * 0.875, buff=0, color=GREEN, stroke_width=5)
        j_vec = Arrow(ctr, ctr + UP * 0.866, buff=0, color=RED, stroke_width=5)
        st = para("Hai vector cơ sở î = (1, 0) xanh và ĵ = (0, 1) đỏ dựng nên toàn bộ lưới tọa độ", 22, WHITE, y=-2.1)
        self.play(Create(plane), GrowArrow(i_vec), GrowArrow(j_vec), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Apply matrix A = [[2, 1], [0, 1.5]] -> grid & vectors shear/stretch!
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Nhân ma trận A = [[2, 1], [0, 1.5]]: Kéo dãn & Trượt lưới!", 28, BLUE))
        mat = [[2.0, 1.0], [0.0, 1.5]]
        st2 = para("Cột 1 đưa î tới (2, 0), cột 2 đưa ĵ tới (1, 1.5) — mọi điểm khác trượt tuyến tính theo!", 22, BLUE, y=-2.1)
        self.play(
            plane.animate.apply_matrix(mat, about_point=ctr),
            i_vec.animate.put_start_and_end_on(ctr, ctr + RIGHT * 1.75),
            j_vec.animate.put_start_and_end_on(ctr, ctr + RIGHT * 0.875 + UP * 1.3),
            ReplacementTransform(st, st2),
            run_time=3.0, rate_func=smooth
        )
        st = st2
        end_vo("s2", t0)

        # S3: Determinant = Area scaling factor
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Định thức det(A) = 3.0 là Hệ số phóng đại Diện tích!", 29, GOLD))
        st3 = para("Hình vuông đơn vị ban đầu có diện tích 1; sau biến đổi, hình bình hành mới có diện tích đúng bằng 3!", 22, GOLD, y=-2.1)
        self.play(ReplacementTransform(st, st3), run_time=2.0)
        st = st3
        end_vo("s3", t0)

        # S4: Linear Regression y = X * beta + epsilon
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Hồi quy Đa biến Bayes: y = X·β + ε", 31, GREEN))
        box_ex = RoundedRectangle(width=7.6, height=1.7, corner_radius=0.2, color=GREEN, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.5, 0])
        ex_txt = para("Ma trận thiết kế X biến vector tham số β ∈ ℝᵖ thành vector dự báo ŷ ∈ ℝⁿ!\nMỗi cột của X là một hướng dự báo trong không gian dữ liệu.", 21, WHITE, y=-3.5)
        self.play(FadeIn(box_ex), FadeIn(ex_txt), run_time=2.0)
        end_vo("s4", t0)

        # S5: Singular matrix det(A) = 0 -> collinearity!
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Khi det(XᵀX) ≈ 0: Đa cộng tuyến làm hậu nghiệm nổ rộng!", 27, RED))
        st5 = para("Nếu hai cột của X tỷ lệ với nhau, không gian bị bẹp xuống đường thẳng → β₁ và β₂ không tách biệt được!", 21, RED, y=-2.1)
        self.play(ReplacementTransform(st, st5), run_time=2.0)
        st = st5
        end_vo("s5", t0)

        # S6: Dot product & Cosine similarity
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Tích vô hướng u·v = ||u||·||v||·cos(θ)", 30, BLUE))
        st6 = para("Tích vô hướng đo mức độ cùng hướng giữa hai vector — nền tảng của phép chiếu vuông góc OLS & Ridge!", 22, BLUE, y=-2.1)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Matrix transpose & Positive Definite
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Ma trận xác định dương: Điều kiện bắt buộc của Hiệp phương sai", 27, GOLD))
        st7 = para("Mọi ma trận hiệp phương sai Σ phải đối xứng và xᵀΣx > 0 để phân phối Chuẩn đa biến hợp lệ!", 21, GOLD, y=-2.1)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.4, 0])
        form = para("y = X·β + ε   |   A biến hình lưới, det(A) đo tỷ lệ thể tích!\nTrong Bayes, hồi quy & hiệp phương sai đều là hình học tuyến tính.", 22, GOLD, y=-5.4)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
