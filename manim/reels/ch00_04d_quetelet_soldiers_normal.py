import json, math, os
import numpy as np
from common import *


class QueteletSoldiersNormal(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 00 · BÀI 0.4 (VÍ DỤ KINH ĐIỂN)",
            "5.738 Người lính Scotland (1846):\nKhi Hình Chuông bước ra Đời thật",
            "Adolphe Quetelet & Quy tắc 68–95–99.7% trên dữ liệu thật",
            hold=2.0,
        )

        # =====================================================================
        # SCENE 1: Real Quetelet 1846 dataset (5,738 Scottish militiamen, inches)
        # Verified classic HistData::ChestSizes counts summing to 5,738!
        # =====================================================================
        mark("s1")
        c = cap("1846: Adolphe Quetelet đo vòng ngực 5.738 lính Scotland", 25, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        chests = list(range(33, 49))
        counts = [3, 18, 81, 185, 420, 749, 1073, 1079, 934, 658, 370, 92, 50, 21, 4, 1]
        assert sum(counts) == 5738
        mu = sum(x * n for x, n in zip(chests, counts)) / 5738.0
        sd = math.sqrt(sum(((x - mu) ** 2) * n for x, n in zip(chests, counts)) / 5738.0)

        sub = para(f"Trước năm 1846, người ta tưởng đường cong chuẩn chỉ xuất hiện trong sai số thiên văn.\nQuetelet đo 5.738 người lính (33–48 inch): μ = {mu:.2f} in, σ = {sd:.2f} in!", 19, WHITE, y=4.45, w=7.6)

        ax = Axes(x_range=[32, 49, 2], y_range=[0, 1250, 250], x_length=7.6, y_length=5.4,
                  axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.5, 0])
        x_lbls = VGroup(*[Text(str(x), font=FONT, font_size=16, color=DIM).next_to(ax.c2p(x, 0), DOWN, buff=0.14) for x in range(34, 49, 2)])
        x_t = para("Số đo vòng ngực (inch)", 18, DIM, y=-2.75, w=5.0)

        bars = VGroup()
        for x, cnt in zip(chests, counts):
            h = max(0.03, cnt * (5.4 / 1250.0))
            r = Rectangle(width=0.38, height=h, color=BLUE, fill_color=BLUE, fill_opacity=0.75, stroke_width=1.2)
            r.move_to(ax.c2p(x, 0) + UP * (h / 2))
            bars.add(r)

        self.play(FadeIn(sub), Create(ax), FadeIn(x_lbls), FadeIn(x_t), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(b, shift=UP*0.35) for b in bars], lag_ratio=0.09), run_time=2.6)
        self.wait(1.2)

        # Overlay exact Normal(mu, sd) scaled by 5738!
        curve = ax.plot(lambda x: 5738.0 * math.exp(-0.5 * ((x - mu) / sd) ** 2) / (sd * math.sqrt(2 * math.pi)),
                        x_range=[32.5, 48.5], color=GOLD, stroke_width=4.5)
        match_t = para("Đường cong Normal(39.83, 2.05²) khớp khít đáng kinh ngạc với cơ thể người thật!\nVì sao? Vì vóc dáng là TỔNG của hàng trăm gen nhỏ + dinh dưỡng độc lập!", 20, GOLD, y=-4.1, w=7.6)
        self.play(Create(curve), FadeIn(match_t), run_time=2.0)
        self.wait(2.0)

        # =====================================================================
        # SCENE 2: Live highlight 68% -> 95% -> 99.7% zones on the real soldiers!
        # =====================================================================
        mark("s2")
        c = swap_cap(self, c, cap("Đặt may quân phục: Quy tắc 68% – 95% – 99.7%!", 26, GREEN))

        zones = [
            (1, GREEN, "±1σ (37.8 – 41.9 inch): Chứa ~68% quân số!\nChỉ cần sản xuất cỡ trung bình quanh 38–42 inch đã vừa hơn 2/3 binh sĩ!"),
            (2, BLUE, "±2σ (35.7 – 43.9 inch): Chứa ~95% quân số!\nXưởng may chuẩn hóa dây chuyền theo khoảng ±2σ để phủ hầu hết đơn hàng!"),
            (3, RED, "±3σ (33.7 – 46.0 inch): Chứa ~99.7% quân số!\nChỉ khoảng 15/5.738 người nằm ngoài ±3σ — cần may đo riêng!"),
        ]
        prev_band = None
        for k_sd, col, msg in zones:
            lo, hi = mu - k_sd * sd, mu + k_sd * sd
            xs = np.linspace(lo, hi, 80)
            pts = [ax.c2p(x, 5738.0 * math.exp(-0.5 * ((x - mu) / sd) ** 2) / (sd * math.sqrt(2 * math.pi))) for x in xs]
            band = Polygon(ax.c2p(lo, 0), *pts, ax.c2p(hi, 0), color=col, fill_color=col, fill_opacity=0.35, stroke_width=2.5)
            new_m = para(msg, 20, col, y=-4.1, w=7.6)
            if prev_band is None:
                self.play(FadeIn(band), Transform(match_t, new_m), run_time=1.6)
            else:
                self.play(ReplacementTransform(prev_band, band), Transform(match_t, new_m), run_time=1.6)
            prev_band = band
            self.wait(2.2)

        # =====================================================================
        # SCENE 3: Real-world lesson — When Normal breaks!
        # =====================================================================
        mark("s3")
        box = RoundedRectangle(width=7.8, height=1.35, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.96).move_to([0, -5.6, 0])
        note_end = para("Nhớ nhanh: Cộng nhiều yếu tố độc lập → Normal (chiều cao, sai số đo)\nNhân nhiều yếu tố (thu nhập, giá cổ phiếu) → Lệch phải (Log-Normal)!", 19, GOLD, y=-5.6, w=7.2)
        self.play(FadeIn(box), FadeIn(note_end), run_time=1.0)
        self.wait(2.4)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
