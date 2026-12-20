"""
Unit test cho Nhóm 6: Adversarial Search (Alpha-Beta Pruning & Expectimax)
Phân công:
- [Thành viên A - Tuấn]: viết test cho choose_move_alpha_beta
- [Thành viên B - Duy]:  viết test cho choose_move_expectimax

Các test case cần viết:
1. [A] test_alpha_beta_returns_valid_safe_move: Bước đi chọn ra hợp lệ, không xuyên tường và tránh va chạm.
2. [B] test_expectimax_returns_valid_safe_move: Expectimax tiến gần goal đồng thời giữ khoảng cách an toàn.
3. [A/B] test_robot_trapped_fallback: Khi bị bao vây mọi hướng, trả về vị trí hiện tại (đứng yên an toàn).
"""
