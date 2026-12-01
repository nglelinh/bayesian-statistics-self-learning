import json, os
from common import *

class ProbabilityCalibration(Scene):
    def construct(self):
        vo_durs = json.load(open(os.environ["VO_DUR_JSON"])) if "VO_DUR_JSON" in os.environ and os.path.exists(os.environ["VO_DUR_JSON"]) else {}
        timeline = []
        def start_vo(sid):
            t0 = float(self.time); timeline.append((sid, t0)); return t0
        def end_vo(sid, t0, fb=2.0):
            rem = (vo_durs[sid] - (float(self.time) - t0) + 5.0) if sid in vo_durs else fb
            self.wait(max(0.5, rem))

        intro_card(self, "CHƯƠNG 00 · BÀI 0.22 (VIDEO 1/2)", "Hiệu chỉnh Xác suất (Calibration) &\nĐộ tin cậy của Mô hình AI Hiện đại")
        c = cap("Mô hình AI dự báo 80% mưa: Thực tế có mưa đúng 80% không?", 26, GOLD)
        self.add(c)

        # S1: Perfect calibration 45-degree diagonal
        t0 = start_vo("s1")
        axes = Axes(x_range=[0, 1, 0.2], y_range=[0, 1, 0.2], x_length=5.6, y_length=4.4,
                    axis_config={"color": DIM, "include_tip": False}).move_to([0, 1.2, 0])
        diag = DashedLine(axes.c2p(0, 0), axes.c2p(1, 1), color=GOLD, stroke_width=3.5)
        st = para("Đường chéo vàng 45° là Hiệu chỉnh hoàn hảo: nói 80% thì thực tế xảy ra đúng 80% số lần!", 21, GOLD, y=-1.6, w=7.6)
        self.play(Create(axes), Create(diag), FadeIn(st), run_time=2.5)
        end_vo("s1", t0)

        # S2: Overconfident Deep Neural Network (S-curve: predicts 0.95 when reality is 0.70!)
        t0 = start_vo("s2")
        c = swap_cap(self, c, cap("Mạng nơ-ron sâu thường Quá tự tin (Overconfident)!", 28, RED))
        pts_bad = [(0.1, 0.25), (0.25, 0.35), (0.5, 0.5), (0.75, 0.62), (0.95, 0.72)]
        bad_line = VMobject(color=RED, stroke_width=4.5).set_points_as_corners([axes.c2p(x, y) for x, y in pts_bad])
        st2 = para("Đường đỏ quá tự tin: AI hô chắc chắn 95%, nhưng thực tế chỉ đúng 72% — cực kỳ nguy hiểm trong y khoa!", 21, RED, y=-1.6, w=7.6)
        self.play(Create(bad_line), ReplacementTransform(st, st2), run_time=2.5)
        st = st2
        end_vo("s2", t0)

        # S3: Calibrated Bayesian model hugs the 45-degree line!
        t0 = start_vo("s3")
        c = swap_cap(self, c, cap("Mô hình Bayes tích phân bất định → Ôm sát đường chéo chuẩn!", 26, GREEN))
        pts_ok = [(0.1, 0.11), (0.25, 0.26), (0.5, 0.49), (0.75, 0.74), (0.92, 0.90)]
        ok_line = VMobject(color=GREEN, stroke_width=4.5).set_points_as_corners([axes.c2p(x, y) for x, y in pts_ok])
        st3 = para("Đường xanh lá đã hiệu chỉnh: dự báo xác suất trung thực, biết nói 'tôi không chắc' khi gặp dữ liệu lạ!", 21, GREEN, y=-1.6, w=7.6)
        self.play(Create(ok_line), ReplacementTransform(st, st3), run_time=2.5)
        st = st3
        end_vo("s3", t0)

        # S4: Measuring calibration: Brier Score & Log Loss (Proper Scoring Rules)
        t0 = start_vo("s4")
        c = swap_cap(self, c, cap("Thước đo chuẩn: Brier Score & Log-Loss (Proper Scoring Rules)", 26, BLUE))
        box_m = RoundedRectangle(width=7.6, height=1.5, corner_radius=0.2, color=BLUE, fill_color=CELL, fill_opacity=0.92).move_to([0, -3.3, 0])
        m_txt = para("Brier = (1/N)∑(pᵢ − yᵢ)²   |   Log-Loss = −(1/N)∑[yᵢ log pᵢ + (1−yᵢ)log(1−pᵢ)]\nLog-Loss phạt cực nặng nếu bạn tự tin 99% mà dự đoán sai!", 20, WHITE, y=-3.3, w=7.1)
        self.play(FadeIn(box_m), FadeIn(m_txt), run_time=2.0)
        end_vo("s4", t0)

        # S5: Expected Calibration Error (ECE)
        t0 = start_vo("s5")
        c = swap_cap(self, c, cap("ECE (Expected Calibration Error): Khoảng cách tới đường chéo", 26, GOLD))
        st5 = para("Chia dự báo thành 10 nhóm (0–10%, ..., 90–100%) rồi lấy trung bình có trọng số |tự tin − chính xác|!", 21, GOLD, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st5), run_time=1.8)
        st = st5
        end_vo("s5", t0)

        # S6: Temperature Scaling & Platt Scaling
        t0 = start_vo("s6")
        c = swap_cap(self, c, cap("Hậu xử lý nhanh: Temperature Scaling làm dịu Softmax!", 28, GREEN))
        st6 = para("Chỉ cần chia logit cho nhiệt độ T > 1 học trên tập validation là kéo đường đỏ về gần đường chéo ngay!", 21, GREEN, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st6), run_time=1.8)
        st = st6
        end_vo("s6", t0)

        # S7: Why Accuracy alone is blind to calibration
        t0 = start_vo("s7")
        c = swap_cap(self, c, cap("Accuracy 90% không đảm bảo xác suất đã được hiệu chỉnh!", 27, RED))
        st7 = para("Trong y khoa, tài chính và xe tự lái, quyết định tối ưu đòi hỏi XÁC SUẤT TRUNG THỰC, không chỉ nhãn 0/1!", 21, RED, y=-1.6, w=7.6)
        self.play(ReplacementTransform(st, st7), run_time=1.8)
        st = st7
        end_vo("s7", t0)

        # S8: Closing formula
        t0 = start_vo("s8")
        box = RoundedRectangle(width=7.8, height=1.4, corner_radius=0.2, color=GOLD, fill_color=CELL, fill_opacity=0.95).move_to([0, -5.4, 0])
        form = para("Mô hình đáng tin cậy = Chính xác cao + Hiệu chỉnh tốt (ECE ≈ 0)!\nLuôn kiểm tra Reliability Diagram, Brier Score và Log-Loss.", 21, GOLD, y=-5.4, w=7.1)
        self.play(FadeIn(box), FadeIn(form), run_time=1.2)
        end_vo("s8", t0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
