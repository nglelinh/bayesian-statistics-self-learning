import json, math, os
from common import *


class ReviewLab14Roadmap(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 12 · ÔN TẬP LAB 1–4",
            "Tổng ôn 4 Trụ cột Kỹ năng:\nTừ Công thức Bayes đến Beta–Binomial!",
            "Chuẩn bị cho Bài kiểm tra 45 phút (10 điểm)",
            hold=2.0,
        )

        mark("s1")
        c = cap("4 dạng bài trọng tâm trong Đề ôn tập 45 phút (Lab 1–4)", 22, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        cards = [
            ("Bài 1 (2.0đ): Xác suất có điều kiện & Bayes", "Lập bảng 4 cột: Prior × Likelihood → Chia tổng Evidence", BLUE, 3.2),
            ("Bài 2 (2.5đ): Mô phỏng Monte Carlo (Monty Hall)", "Lặp 10.000 ván kiểm chứng xác suất Đổi cửa = 2/3", GREEN, 1.3),
            ("Bài 3 (2.5đ): Phân phối Chuẩn N(μ, σ²)", "Dùng norm.cdf(x) tính xác suất & norm.ppf(q) tìm phân vị", GOLD, -0.6),
            ("Bài 4 (3.0đ): Cập nhật liên hợp Beta–Binomial", "α_post = α₀ + k, β_post = β₀ + (n−k) → 95% Credible Interval", RED, -2.5),
        ]
        for h_t, b_t, col, y in cards:
            bx = RoundedRectangle(width=7.5, height=1.45, corner_radius=0.16, color=col, fill_color=CELL, fill_opacity=0.95).move_to([0, y, 0])
            tx = para(f"{h_t}\n{b_t}", 18, col, y=y, w=7.1)
            self.play(FadeIn(bx, shift=UP * 0.2), FadeIn(tx), run_time=1.1)
            self.wait(0.8)

        box = RoundedRectangle(width=7.8, height=1.35, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -4.75, 0])
        form = para("Mẹo đạt điểm tối đa: Luôn kiểm tra tổng xác suất = 1,\nviết rõ giả thiết Prior và đối chiếu mô phỏng với công thức giải tích!", 18, GOLD, y=-4.75, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
