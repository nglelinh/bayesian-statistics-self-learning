import json, os
from common import *

class BayesNetExplainingAway(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=1.5):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 0.8) if sid in vo_durs else fb
            self.wait(max(0.4, rem))

        c = cap("Mạng Bayes & Hiệu ứng Explaining Away", 34, GOLD)
        pos = {"C": [0, 3.3, 0], "S": [-2.3, 0.8, 0], "R": [2.3, 0.8, 0], "W": [0, -1.7, 0]}
        names = {"C": "Mây (C)", "S": "Vòi phun (S)", "R": "Mưa (R)", "W": "Cỏ ướt (W)"}
        boxes = {k: RoundedRectangle(width=3.1, height=1.3, corner_radius=0.2, color=BLUE, fill_color=CELL, fill_opacity=0.95).move_to(pos[k]) for k in pos}
        edges = [
            Arrow(boxes["C"].get_bottom()+LEFT*0.4, boxes["S"].get_top(), buff=0.1, color=DIM, stroke_width=3.5),
            Arrow(boxes["C"].get_bottom()+RIGHT*0.4, boxes["R"].get_top(), buff=0.1, color=DIM, stroke_width=3.5),
            Arrow(boxes["S"].get_bottom(), boxes["W"].get_top()+LEFT*0.4, buff=0.1, color=DIM, stroke_width=3.5),
            Arrow(boxes["R"].get_bottom(), boxes["W"].get_top()+RIGHT*0.4, buff=0.1, color=DIM, stroke_width=3.5),
        ]

        pC = ValueTracker(0.50); pS = ValueTracker(0.30); pR = ValueTracker(0.50); pW = ValueTracker(0.647)
        trackers = {"C": pC, "S": pS, "R": pR, "W": pW}

        def node_label(k):
            v = trackers[k].get_value()
            col = GOLD if k == "S" else WHITE
            return Text(f"{names[k]}\nP = {100*v:.1f}%", font=FONT, font_size=22, color=col, line_spacing=1.0).move_to(pos[k])

        lbls = VGroup(*[always_redraw(lambda k=k: node_label(k)) for k in pos])
        self.add(c)

        # S1: Prior state
        t0 = start_vo("s1")
        st = para("Trạng thái ban đầu (chưa quan sát): P(Vòi phun) = 30.0%", 24, WHITE, y=-3.4)
        self.play(*[FadeIn(b) for b in boxes.values()], *[Create(e) for e in edges], FadeIn(lbls), FadeIn(st), run_time=1.6)
        end_vo("s1", t0)

        # S2: Observe Wet Grass W = 1 -> S jumps to 43.0%, R jumps to 70.8%
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Bước 1: Quan sát thấy Cỏ ướt (W = 1)!", 33, GREEN))
        st2 = para("Cỏ ướt làm cả hai nguyên nhân cùng tăng vọt:\nP(Vòi phun) 30% → 43.0%  |  P(Mưa) 50% → 70.8%", 23, GREEN, y=-3.4)
        self.play(
            boxes["W"].animate.set_stroke(GREEN, width=5),
            edges[2].animate.set_color(GREEN), edges[3].animate.set_color(GREEN),
            pW.animate.set_value(1.0), pS.animate.set_value(0.430), pR.animate.set_value(0.708), pC.animate.set_value(0.576),
            ReplacementTransform(st, st2),
            run_time=2.5, rate_func=smooth
        )
        st = st2
        end_vo("s2", t0)

        # S3: Observe Rain R = 1 -> Explaining Away! S drops from 43.0% to 19.4%
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Bước 2: Biết thêm Trời mưa (R = 1)!", 33, RED))
        st3 = para("EXPLAINING AWAY: Mưa đã giải thích cỏ ướt!\nP(Vòi phun) tụt mạnh từ 43.0% xuống còn 19.4%!", 24, RED, y=-3.4)
        self.play(
            boxes["R"].animate.set_stroke(RED, width=5),
            boxes["S"].animate.set_stroke(GOLD, width=5),
            pR.animate.set_value(1.0), pS.animate.set_value(0.194), pC.animate.set_value(0.800),
            ReplacementTransform(st, st3),
            run_time=2.5, rate_func=smooth
        )
        end_vo("s3", t0)

        t0 = start_vo("s4")
        box = RoundedRectangle(width=7.8, height=1.6, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -5.3, 0])
        form = para("P(C, S, R, W) = P(C)·P(S|C)·P(R|C)·P(W|S, R)\nQuan sát nút hội tụ (Collider) nối hai nguyên nhân lại với nhau!", 22, GOLD, y=-5.3)
        self.play(FadeIn(box), FadeIn(form), run_time=0.9)
        end_vo("s4", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
