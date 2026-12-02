import json, math, os
from common import *


class TwoPartHurdleGlm(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 06 · BÀI 6.4 (GLM HIỆN ĐẠI)",
            "Mô hình Hai phần (Logistic + Poisson):\nDự báo Doanh thu Kỳ vọng Thực chiến",
            "Tách riêng 'Có mua không?' (Logistic) & 'Mua bao nhiêu?' (Poisson)",
            hold=2.0,
        )

        mark("s1")
        c = cap("Bài toán TMĐT: 75% khách không mua — 25% khách mua nhiều đơn!", 21, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        b_in = RoundedRectangle(width=6.8, height=1.1, corner_radius=0.16, color=BLUE, fill_color=CELL, fill_opacity=0.95).move_to([0, 3.6, 0])
        t_in = para("Khách hàng truy cập (ngân sách, lịch sử, nguồn click)", 19, BLUE, y=3.6, w=6.4)

        b1 = RoundedRectangle(width=3.55, height=2.2, corner_radius=0.16, color=GREEN, fill_color=CELL, fill_opacity=0.95).move_to([-1.95, 1.0, 0])
        t1 = para("TẦNG 1: LOGISTIC\nXác suất mua hàng\n\np = P(Mua = 1)\n= 25%  (0.25)", 18, GREEN, x=-1.95, y=1.0, w=3.2)

        b2 = RoundedRectangle(width=3.55, height=2.2, corner_radius=0.16, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([1.95, 1.0, 0])
        t2 = para("TẦNG 2: POISSON\nSố đơn nếu có mua\n\nλ = E[Số đơn | Mua]\n= 3.2 đơn", 18, GOLD, x=1.95, y=1.0, w=3.2)

        a1 = Arrow(b_in.get_bottom() + LEFT * 1.0, b1.get_top(), buff=0.08, color=GREEN)
        a2 = Arrow(b_in.get_bottom() + RIGHT * 1.0, b2.get_top(), buff=0.08, color=GOLD)

        self.play(FadeIn(b_in), FadeIn(t_in), Create(a1), Create(a2), FadeIn(b1), FadeIn(t1), FadeIn(b2), FadeIn(t2), run_time=2.2)
        self.wait(1.6)

        mark("s2")
        res_b = RoundedRectangle(width=7.4, height=1.8, corner_radius=0.18, color=RED, fill_color="#1d2432", fill_opacity=0.96).move_to([0, -1.7, 0])
        res_t = para("KẾT HỢP HAI TẦNG (Mô hình Hurdle / Zero-Inflated):\nSố đơn kỳ vọng = p × λ = 0.25 × 3.2 = 0.80 đơn/khách!\nNếu mỗi đơn lãi 200k → Doanh thu kỳ vọng = 160k/khách!", 19, WHITE, y=-1.7, w=7.0)
        a3 = Arrow(b1.get_bottom(), res_b.get_top() + LEFT * 1.2, buff=0.08, color=GREEN)
        a4 = Arrow(b2.get_bottom(), res_b.get_top() + RIGHT * 1.2, buff=0.08, color=GOLD)
        self.play(Create(a3), Create(a4), FadeIn(res_b), FadeIn(res_t), run_time=1.8)
        self.wait(1.8)

        box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -4.45, 0])
        form = para("GLM Bayes hiện đại (Tín dụng · Dịch tễ · Media Mix Modeling):\nLuôn truyền TOÀN BỘ mẫu hậu nghiệm (p⁽ˢ⁾, λ⁽ˢ⁾) qua công thức để đo cả Rủi ro!", 18, GOLD, y=-4.45, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
