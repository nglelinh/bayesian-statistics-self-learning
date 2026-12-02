import json, math, os
from common import *


class DagForkChainCollider(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 05 · BÀI 5.2 (NHÂN QUẢ DAG)",
            "Ba Cấu trúc Vàng của DAG:\nFork · Chain · Collider — Khi nào Kiểm soát Z?",
            "Kiểm soát nhầm Collider tạo ra Tương quan Giả!",
            hold=2.0,
        )

        # Helper to draw 3-node mini DAG
        def node(txt, pos, col):
            c = Circle(radius=0.45, color=col, fill_color=CELL, fill_opacity=0.96, stroke_width=3).move_to(pos)
            t = Text(txt, font=FONT, font_size=24, color=col).move_to(c)
            return VGroup(c, t)

        # 1. FORK: X <- Z -> Y (Control for Z!)
        mark("s1")
        c = cap("1. Cấu trúc CHẠC (Fork: X ← Z → Y) — PHẢI kiểm soát Z!", 22, BLUE)
        self.play(FadeIn(c), run_time=0.5)
        nZ = node("Z", [0, 3.2, 0], GOLD)
        nX = node("X", [-2.2, 1.1, 0], BLUE)
        nY = node("Y", [2.2, 1.1, 0], BLUE)
        a1 = Arrow(nZ[0].get_bottom() + LEFT * 0.2, nX[0].get_top() + RIGHT * 0.15, buff=0.08, color=GOLD)
        a2 = Arrow(nZ[0].get_bottom() + RIGHT * 0.2, nY[0].get_top() + LEFT * 0.15, buff=0.08, color=GOLD)
        st = para("Ví dụ: Z = Mùa hè nóng → vừa làm tăng bán Kem (X) vừa tăng Đuối nước (Y).\nNếu KHÔNG kiểm soát Z, ta tưởng Kem gây đuối nước! → PHẢI điều chỉnh Z!", 19, BLUE, y=-1.3, w=7.6)
        self.play(FadeIn(nZ), FadeIn(nX), FadeIn(nY), Create(a1), Create(a2), FadeIn(st), run_time=2.2)
        self.wait(2.2)

        # 2. CHAIN: X -> Z -> Y (Mediator: DO NOT control if you want total effect!)
        mark("s2")
        wipe(self, keep=[c], rt=0.45)
        c = swap_cap(self, c, cap("2. Cấu trúc CHUỖI (Chain: X → Z → Y) — CHẶN tổng tác động!", 21, GREEN))
        nX2 = node("X", [-2.5, 2.1, 0], GREEN)
        nZ2 = node("Z", [0, 2.1, 0], GOLD)
        nY2 = node("Y", [2.5, 2.1, 0], GREEN)
        b1 = Arrow(nX2[0].get_right(), nZ2[0].get_left(), buff=0.08, color=GREEN)
        b2 = Arrow(nZ2[0].get_right(), nY2[0].get_left(), buff=0.08, color=GREEN)
        st2 = para("Ví dụ: Điều trị (X) → Giảm nấm (Z) → Cây lớn nhanh (Y).\nNếu đưa biến trung gian Z vào hồi quy, tác động của X biến mất! → ĐỪNG kiểm soát Z!", 19, GREEN, y=-1.3, w=7.6)
        self.play(FadeIn(nX2), FadeIn(nZ2), FadeIn(nY2), Create(b1), Create(b2), FadeIn(st2), run_time=2.2)
        self.wait(2.2)

        # 3. COLLIDER: X -> Z <- Y (NEVER control for Z!)
        mark("s3")
        wipe(self, keep=[c], rt=0.45)
        c = swap_cap(self, c, cap("3. Cấu trúc HỘI TỤ (Collider: X → Z ← Y) — CẤM kiểm soát Z!", 21, RED))
        nX3 = node("X", [-2.2, 3.2, 0], CYAN if "CYAN" in globals() else BLUE)
        nY3 = node("Y", [2.2, 3.2, 0], CYAN if "CYAN" in globals() else BLUE)
        nZ3 = node("Z", [0, 1.1, 0], RED)
        c1 = Arrow(nX3[0].get_bottom() + RIGHT * 0.15, nZ3[0].get_top() + LEFT * 0.2, buff=0.08, color=RED)
        c2 = Arrow(nY3[0].get_bottom() + LEFT * 0.15, nZ3[0].get_top() + RIGHT * 0.2, buff=0.08, color=RED)
        spurious = DashedLine(nX3[0].get_right(), nY3[0].get_left(), color=GOLD, stroke_width=3.5)
        st3 = para("Ví dụ: Tài năng (X) & Ngoại hình (Y) độc lập nhau, cùng giúp thành Người nổi tiếng (Z).\nNếu chỉ lọc nhóm Người nổi tiếng (điều kiện hóa Z), X & Y bỗng tương quan ÂM giả tạo!", 18, RED, y=-1.3, w=7.6)
        self.play(FadeIn(nX3), FadeIn(nY3), FadeIn(nZ3), Create(c1), Create(c2), FadeIn(st3), run_time=2.0)
        self.play(Create(spurious), run_time=1.4)
        self.wait(2.2)

        box = RoundedRectangle(width=7.8, height=1.45, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -4.4, 0])
        form = para("Nguyên tắc vàng với DAG:\nĐóng đường cửa sau (Fork) ✓   |   Không chặn trung gian (Chain) ✗   |   Không mở Collider ✗", 18, GOLD, y=-4.4, w=7.2)
        self.play(FadeIn(box), FadeIn(form), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
