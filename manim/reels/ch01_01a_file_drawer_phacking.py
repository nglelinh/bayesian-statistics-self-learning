import json, math, os
import numpy as np
from common import *


class FileDrawerPhacking(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        intro_card(
            self,
            "CHƯƠNG 01 · BÀI 1.1 (VIDEO 1/2)",
            "20 Phòng Lab & Ngăn kéo Hồ sơ:\nVì sao 100% bài báo có thể sai?",
            "Cơ chế Thiên lệch Công bố (File Drawer Problem)",
            hold=2.0,
        )

        mark("s1")
        c = cap("20 phòng lab cùng kiểm định 1 giả thuyết HOÀN TOÀN SAI!", 24, GOLD)
        self.play(FadeIn(c), run_time=0.5)

        sub = para("Giả sử kẹo dẻo 20 màu KHÔNG hề gây mụn (H₀ ĐÚNG 100%).\nNhưng 20 phòng lab đều dùng ngưỡng α = 0.05 để kiểm định:", 20, WHITE, y=4.7, w=7.6)

        # 4x5 grid of 20 labs
        p_vals = [
            0.42, 0.71, 0.18, 0.63, 0.29,
            0.85, 0.54, 0.11, 0.37, 0.92,
            0.66, 0.23, 0.031, 0.49, 0.77,
            0.15, 0.88, 0.34, 0.59, 0.44,
        ]
        labs = VGroup()
        for i in range(20):
            r, col_i = divmod(i, 5)
            x = -3.0 + col_i * 1.5
            y = 3.1 - r * 1.35
            box = RoundedRectangle(width=1.32, height=1.05, corner_radius=0.12, color=DIM, fill_color=CELL, fill_opacity=0.95, stroke_width=2).move_to([x, y, 0])
            lbl = Text(f"Lab {i+1}\n...", font=FONT, font_size=15, color=DIM).move_to(box)
            labs.add(VGroup(box, lbl))

        self.play(FadeIn(sub), FadeIn(labs), run_time=1.2)

        # Reveal p-values wave by wave; Lab 13 hits p = 0.031 (RED FALSE POSITIVE!)
        for r in range(4):
            anims = []
            for col_i in range(5):
                idx = r * 5 + col_i
                pv = p_vals[idx]
                is_sig = pv < 0.05
                col = RED if is_sig else DIM
                new_t = Text(f"Lab {idx+1}\np={pv:.3f}" if is_sig else f"Lab {idx+1}\np={pv:.2f}",
                             font=FONT, font_size=15, color=GOLD if is_sig else WHITE).move_to(labs[idx][0])
                anims.append(labs[idx][0].animate.set_stroke(col, width=4 if is_sig else 1.5).set_fill(RED if is_sig else CELL, opacity=0.35 if is_sig else 0.9))
                anims.append(Transform(labs[idx][1], new_t))
            self.play(*anims, run_time=0.85)

        flash = para("Lab 13 tình cờ trúng p = 0.031 < 0.05 (xác suất 1/20 = 5%)!\nĐiều gì xảy ra khi các tạp chí CHỈ đăng bài có p < 0.05?", 20, RED, y=-2.55, w=7.6)
        self.play(FadeIn(flash), run_time=1.0)
        self.wait(1.6)

        # Scene 2: Animate 19 labs sliding into dark FILE DRAWER, 1 lab flying to JOURNAL!
        mark("s2")
        c = swap_cap(self, c, cap("19 kết quả âm tính bị giấu — Chỉ 1 dương tính giả lên báo!", 24, RED))

        drawer = RoundedRectangle(width=3.6, height=2.1, corner_radius=0.18, color=DIM, fill_color="#18181c", fill_opacity=0.96, stroke_width=2.5).move_to([-2.0, -4.4, 0])
        d_lbl = para("NGĂN KÉO HỒ SƠ\n(File Drawer)\n19 lab bị bỏ xó!", 18, DIM, x=-2.0, y=-4.4, w=3.2)
        journal = RoundedRectangle(width=3.6, height=2.1, corner_radius=0.18, color=GOLD, fill_color="#2a2110", fill_opacity=0.96, stroke_width=3).move_to([2.0, -4.4, 0])
        j_lbl = para("TẠP CHÍ KHOA HỌC\n'Kẹo màu #13 gây mụn!\n(p = 0.031)'", 18, GOLD, x=2.0, y=-4.4, w=3.2)

        self.play(FadeIn(drawer), FadeIn(d_lbl), FadeIn(journal), FadeIn(j_lbl), run_time=1.0)

        move_anims = []
        for idx in range(20):
            if idx == 12:
                move_anims.append(labs[idx].animate.scale(0.85).move_to([2.0, -3.55, 0]))
            else:
                move_anims.append(labs[idx].animate.scale(0.35).set_opacity(0.25).move_to([-2.0, -4.4, 0]))
        self.play(*move_anims, run_time=2.2)

        concl = para("Độc giả chỉ thấy 1 bài báo duy nhất → Tưởng 100% khoa học ủng hộ!\nĐó là gốc rễ của Khủng hoảng Tái lập (chỉ ~36% nghiên cứu Tâm lý học tái lập được).", 19, GOLD, y=1.0, w=7.6)
        self.play(FadeOut(sub), FadeOut(flash), FadeIn(concl), run_time=1.2)
        self.wait(2.6)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
