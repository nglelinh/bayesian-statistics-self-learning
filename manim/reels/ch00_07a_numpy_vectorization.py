import json, os
from common import *

class NumpyVectorization(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 6.2) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        c = cap("Python & Vector hóa NumPy cho Suy diễn Bayes", 31, GOLD)
        self.add(c)

        # S1: Python loop vs NumPy vector
        t0 = start_vo("s1")
        cells_a = VGroup(*[Square(side_length=0.9, color=BLUE, fill_color=CELL, fill_opacity=0.9).move_to([-2.4 + i*1.2, 2.2, 0]) for i in range(5)])
        nums_a = VGroup(*[Text(str(v), font=FONT, font_size=24, color=WHITE).move_to(cells_a[i]) for i, v in enumerate([1, 2, 3, 4, 5])])
        st = para("Vòng lặp for trong Python xử lý từng phần tử một — chậm gấp hàng trăm lần với 1 triệu điểm!", 22, WHITE, y=0.6)
        self.play(LaggedStart(*[FadeIn(c_i) for c_i in cells_a], lag_ratio=0.15), FadeIn(nums_a), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Pointer steps one by one vs SIMD simultaneous update
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Vector hóa: Tính cả mảng cùng một nhịp trong C", 30, GREEN))
        cells_b = VGroup(*[Square(side_length=0.9, color=GREEN, fill_color=GREEN, fill_opacity=0.3).move_to([-2.4 + i*1.2, -0.6, 0]) for i in range(5)])
        nums_b = VGroup(*[Text(str(v*v), font=FONT, font_size=24, color=GREEN).move_to(cells_b[i]) for i, v in enumerate([1, 2, 3, 4, 5])])
        st2 = para("NumPy x ** 2 biến đổi đồng loạt toàn bộ mảng trong một lệnh C duy nhất!", 23, GREEN, y=0.6)
        self.play(FadeIn(cells_b), FadeIn(nums_b), ReplacementTransform(st, st2), run_time=2.0)
        st = st2
        end_vo("s2", t0)

        # S3: Grid Approximation for Bayes in 4 lines of NumPy
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Grid Approximation: Giải bài toán Bayes trong 4 dòng!", 29, GOLD))
        code_box = RoundedRectangle(width=7.6, height=2.3, corner_radius=0.2, color=BLUE, fill_color=CELL, fill_opacity=0.95).move_to([0, -2.5, 0])
        code_txt = para("p_grid = np.linspace(0, 1, 1000)\nprior = stats.beta.pdf(p_grid, 2, 8)\nlike = stats.binom.pmf(6, 20, p_grid)\npost = (prior * like) / np.sum(prior * like)", 21, GOLD, y=-2.5)
        self.play(FadeIn(code_box), FadeIn(code_txt), run_time=2.2)
        end_vo("s3", t0)

        # S4: Broadcasting intuition
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Broadcasting: Nhân lưới 2D (α, β) không cần vòng lặp", 29, BLUE))
        st4 = para("Khi có 2 tham số (α, β), phép cộng vector cột + vector hàng tự bung thành lưới 2D trong bộ nhớ!", 22, BLUE, y=0.6)
        self.play(ReplacementTransform(st, st4), run_time=2.0)
        st = st4
        end_vo("s4", t0)

        # S5: Reproducibility with np.random.default_rng(seed)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Tái lập kết quả (Reproducibility) với Random Seed", 29, RED))
        st5 = para("Luôn dùng rng = np.random.default_rng(42) để mọi lần chạy lại cho cùng chuỗi mẫu ngẫu nhiên!", 22, RED, y=0.6)
        self.play(ReplacementTransform(st, st5), run_time=1.8)
        st = st5
        end_vo("s5", t0)

        # S6: Memory & Float64 precision
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Dấu phẩy động Float64 & Tránh lỗi chia cho 0", 30, GREEN))
        st6 = para("Mặc định NumPy dùng float64 (16 chữ số có nghĩa) — nhưng vẫn phải tính trên thang log khi tích lớn!", 22, GREEN, y=0.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Ecosystem NumPy -> SciPy -> PyMC / ArviZ
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Hệ sinh thái Bayes: NumPy → SciPy → PyMC → ArviZ", 29, GOLD))
        st7 = para("NumPy tính mảng, SciPy cung cấp hàm mật độ, PyMC chạy NUTS MCMC và ArviZ vẽ chẩn đoán!", 22, GOLD, y=0.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing takeaway
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.2, 0])
        form = para("Vector hóa thay vòng lặp + Seed cố định = Mã nguồn Bayes nhanh & tái lập!", 23, GOLD, y=-5.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
