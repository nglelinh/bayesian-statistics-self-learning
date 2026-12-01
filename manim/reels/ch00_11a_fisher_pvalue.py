import json, os, math
from common import *

class FisherTeaPvalue(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.11 (VIDEO 1/2)", "Thí nghiệm Tách trà Fisher &\nBản chất thực sự của P-value")
        c = cap("Thí nghiệm 8 tách trà của Fisher & P-value", 32, GOLD)
        self.add(c)

        # S1: 8 cups (4 milk-first, 4 tea-first)
        t0 = start_vo("s1")
        cups = VGroup()
        for i in range(8):
            col_c = BLUE if i < 4 else GOLD
            sq = RoundedRectangle(width=1.45, height=1.1, corner_radius=0.16, color=col_c, fill_color=CELL, fill_opacity=0.92)
            sq.move_to([-2.7 + (i % 4) * 1.8, 3.0 - (i // 4) * 1.45, 0])
            tx = Text(f"#{i+1}", font=FONT, font_size=24, color=col_c).move_to(sq)
            cups.add(VGroup(sq, tx))
        st = para("8 tách trà: 4 tách rót sữa trước (xanh) & 4 tách rót trà trước (vàng)", 22, WHITE, y=-0.3, w=7.6)
        self.play(LaggedStart(*[FadeIn(cu, scale=0.8) for cu in cups], lag_ratio=0.12), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Null hypothesis H0: pure guessing -> C(8,4) = 70 combinations
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Giả thuyết không H₀: Chỉ đoán mò ngẫu nhiên", 31, BLUE))
        st2 = para("Số cách chọn 4 tách từ 8 tách là C(8, 4) = 70 tổ hợp đồng khả năng!", 22, BLUE, y=-0.3, w=7.6)
        self.play(ReplacementTransform(st, st2), run_time=1.8)
        st = st2
        end_vo("s2", t0)

        # S3: Hypergeometric distribution bar chart (k = 0,1,2,3,4 correct)
        t0 = start_vo("s3")
        axes = Axes(x_range=[-0.5, 4.5, 1], y_range=[0, 0.55, 0.1], x_length=7.0, y_length=3.0,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, -2.5, 0])
        probs = [1/70, 16/70, 36/70, 16/70, 1/70]
        bars = VGroup()
        for k, pr in enumerate(probs):
            h = max(0.08, pr * (3.0 / 0.55))
            r = Rectangle(width=0.85, height=h, color=BLUE, fill_color=BLUE, fill_opacity=0.7).move_to(axes.c2p(k, 0) + UP*(h/2))
            bars.add(r)
        st3 = para("Nếu đoán đúng cả 4/4: chỉ có 1/70 ≈ 0.0143 → đây chính là p-value!", 22, GOLD, y=-0.3, w=7.6)
        self.play(Create(axes), LaggedStart(*[FadeIn(b, shift=UP*0.2) for b in bars], lag_ratio=0.15), ReplacementTransform(st, st3), run_time=2.5)
        self.play(bars[4].animate.set_fill(RED, opacity=0.95).set_stroke(RED, width=4), run_time=1.0)
        st = st3
        end_vo("s3", t0)

        # S4: Formal definition of p-value
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Định nghĩa chuẩn: p = P(Dữ liệu cực đoan ≥ quan sát | H₀)", 27, RED))
        st4 = para("P-value giả định H₀ ĐÚNG rồi hỏi dữ liệu ta thấy hiếm đến mức nào — KHÔNG phải P(H₀ đúng)!", 21, RED, y=-0.3, w=7.6)
        self.play(ReplacementTransform(st, st4), run_time=1.8)
        st = st4
        end_vo("s4", t0)

        # S5: Arbitrary 0.05 threshold cliff
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("Ngưỡng p < 0.05: Ranh giới quy ước, không phải chân lý!", 28, GOLD))
        st5 = para("p = 0.049 và p = 0.051 gần như mang cùng mức bằng chứng — nhưng NHST tách thành Có / Không!", 21, GOLD, y=-0.3, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=1.8)
        st = st5
        end_vo("s5", t0)

        # S6: Large sample size trap (statistically significant != practically important)
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Bẫy cỡ mẫu lớn: p < 0.001 nhưng hiệu ứng vô nghĩa!", 28, GREEN))
        st6 = para("Với n = 100.000, chênh lệch 0.01% cũng cho p < 0.001 — luôn báo cáo độ lớn hiệu ứng!", 21, GREEN, y=-0.3, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: P-hacking / Multiple testing inflation
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Kiểm định lặp 20 lần: Chắc chắn có 1 lần p < 0.05 giả!", 28, RED))
        st7 = para("1 − 0.95²⁰ = 64% khả năng thấy ít nhất 1 kết quả 'có ý nghĩa' hoàn toàn do ngẫu nhiên!", 21, RED, y=-0.3, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing summary box
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.5, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.3, 0])
        form = para("p-value = P(Dữ liệu ≥ quan sát | H₀)  ≠  P(H₀ | Dữ liệu)\nLuôn đọc kèm độ lớn hiệu ứng và khoảng bất định!", 22, GOLD, y=-5.3, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
