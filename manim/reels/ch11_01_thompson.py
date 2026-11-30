import json, os
import numpy as np
from scipy import stats
from common import *

TRUE_P = [0.12, 0.24, 0.08]
COLS = [BLUE, GOLD, GREEN]
NAMES = ["A", "B", "C"]

class ThompsonBandit(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=1.5):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 0.8) if sid in vo_durs else fb
            self.wait(max(0.4, rem))

        c = cap("Thompson Sampling: Multi-Armed Bandit", 34, GOLD)
        axes = Axes(x_range=[0, 0.5, 0.1], y_range=[0, 14, 4], x_length=7.4, y_length=4.8,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 0.9, 0])
        self.add(c)

        a = [2, 2, 2]; b = [10, 10, 10]; pulls = [0, 0, 0]
        def make_curves():
            g = VGroup()
            for k in range(3):
                g.add(axes.plot(lambda x, al=a[k], be=b[k]: min(13.8, stats.beta.pdf(x, al, be)),
                                x_range=[0.005, 0.495], color=COLS[k], stroke_width=4))
            return g

        t0 = start_vo("s1")
        curves = make_curves()
        st = para("Khởi đầu 3 nhánh A, B, C cùng prior Beta(2, 10)", 24, WHITE, y=-2.8)
        self.play(Create(axes), Create(curves), FadeIn(st), run_time=1.4)

        rng = np.random.default_rng(111)
        # 5 visible rounds of sampling + updating
        for rnd in range(1, 6):
            draws = [float(rng.beta(a[k], b[k])) for k in range(3)]
            pick = int(np.argmax(draws))
            # simulate batch of 12 users on winning arm so curve morphs visibly
            wins = int(rng.binomial(12, TRUE_P[pick]))
            a[pick] += wins; b[pick] += (12 - wins); pulls[pick] += 12
            dots = VGroup(*[Dot(axes.c2p(min(0.49, draws[k]), 0.4), radius=0.12 if k == pick else 0.08, color=COLS[k]) for k in range(3)])
            new_curves = make_curves()
            new_st = para(f"Vòng {rnd}: rút mẫu cao nhất ở nhánh {NAMES[pick]} (θ̃={draws[pick]:.2f})\n+{wins}/12 lượt thắng → cập nhật Beta({a[pick]}, {b[pick]})", 23, COLS[pick], y=-2.8)
            self.play(FadeIn(dots, scale=1.5), ReplacementTransform(st, new_st), run_time=0.7)
            st = new_st
            self.play(Transform(curves, new_curves), FadeOut(dots), run_time=0.75)
        end_vo("s1", t0)

        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Sau 150 lượt: lưu lượng dồn hẳn sang nhánh B!", 31, GOLD))
        a = [6, 36, 4]; b = [44, 114, 46]
        new_curves = make_curves()
        st2 = para("Nhánh B (vàng) nổi bật cao & hẹp quanh 24%\nNhánh A và C ít được kéo hơn → giảm hối tiếc (regret)!", 23, GOLD, y=-2.8)
        self.play(Transform(curves, new_curves), ReplacementTransform(st, st2), run_time=2.2, rate_func=smooth)
        end_vo("s2", t0)

        t0 = start_vo("s3")
        box = RoundedRectangle(width=7.8, height=1.6, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.92).move_to([0, -5.2, 0])
        form = para("1. Rút θ̃ₖ ~ Beta(αₖ, βₖ)   2. Chọn argmax θ̃ₖ   3. Cập nhật\nTự động cân bằng Khám phá – Khai thác theo thời gian thực!", 22, GOLD, y=-5.2)
        self.play(FadeIn(box), FadeIn(form), run_time=0.9)
        end_vo("s3", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
