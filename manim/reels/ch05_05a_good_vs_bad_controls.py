import json, math, os
from common import *


class GoodVsBadControls(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 05 · BÀI 5.5 (A/B TEST HIỆN ĐẠI)",
            "Good Control vs Bad Control:\nĐừng Đưa Biến Sau Can thiệp vào A/B Test!",
            "Tính năng mới (T) → Số lượt click (M) → Doanh thu (Y)",
            hold=2.0,
        )

        mark("s1")
        c = cap("A/B Test: Tính năng T có làm tăng Doanh thu Y không?", 23, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        bT = RoundedRectangle(width=2.1, height=1.1, corner_radius=0.14, color=BLUE, fill_color=CELL, fill_opacity=0.95).move_to([-2.6, 2.7, 0])
        tT = para("Tính năng T\n(A/B)", 18, BLUE, x=-2.6, y=2.7, w=1.9)
        bM = RoundedRectangle(width=2.1, height=1.1, corner_radius=0.14, color=RED, fill_color=CELL, fill_opacity=0.95).move_to([0.0, 2.7, 0])
        tM = para("Lượt Click M\n(Trung gian)", 18, RED, x=0.0, y=2.7, w=1.9)
        bY = RoundedRectangle(width=2.1, height=1.1, corner_radius=0.14, color=GREEN, fill_color=CELL, fill_opacity=0.95).move_to([2.6, 2.7, 0])
        tY = para("Doanh thu Y\n(Mục tiêu)", 18, GREEN, x=2.6, y=2.7, w=1.9)
        a1 = Arrow(bT.get_right(), bM.get_left(), buff=0.08, color=BLUE)
        a2 = Arrow(bM.get_right(), bY.get_left(), buff=0.08, color=GREEN)

        self.play(FadeIn(bT), FadeIn(tT), FadeIn(bM), FadeIn(tM), FadeIn(bY), FadeIn(tY), Create(a1), Create(a2), run_time=1.8)

        # Show bar comparison: Correct Model Y ~ T (+12% lift!) vs Bad Control Y ~ T + M (~0% lift!)
        mark("s2")
        c1 = RoundedRectangle(width=3.55, height=2.4, corner_radius=0.18, color=GREEN, fill_color=CELL, fill_opacity=0.94).move_to([-1.95, 0.0, 0])
        ct1 = para("CHUẨN: Y ~ T\n\nƯớc lượng tác động:\n+12% Doanh thu ✓\n(Bắt trọn hiệu ứng qua M)", 18, GREEN, x=-1.95, y=0.0, w=3.2)
        c2 = RoundedRectangle(width=3.55, height=2.4, corner_radius=0.18, color=RED, fill_color=CELL, fill_opacity=0.94).move_to([1.95, 0.0, 0])
        ct2 = para("SAI LẦM: Y ~ T + M\n\nƯớc lượng tác động:\n≈ 0% Doanh thu ✗\n(Đã chặn mất biến M!)", 18, RED, x=1.95, y=0.0, w=3.2)
        self.play(FadeIn(c1), FadeIn(ct1), FadeIn(c2), FadeIn(ct2), run_time=1.8)
        self.wait(2.2)

        box = RoundedRectangle(width=7.8, height=1.8, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -3.5, 0])
        form = para("• GOOD CONTROL: Biến đo TRƯỚC thí nghiệm (tuổi tài khoản, chi tiêu cũ) → Giảm nhiễu!\n• BAD CONTROL: Biến chịu tác động SAU can thiệp (lượt click, thời gian xem) → Làm méo kết quả!", 18, GOLD, y=-3.5, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        self.wait(2.6)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
