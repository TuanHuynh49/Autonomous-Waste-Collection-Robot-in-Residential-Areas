"""
Unit test cho Nhóm 6: Adversarial Search (Minimax, Alpha-Beta Pruning, Expectimax)
Người phụ trách: [Thành viên B]
Lịch trình: Ngày 7 - Ngày 8

Các test case cần viết trong file này:
1. test_alpha_beta_returns_valid_safe_move: Bước đi chọn ra là ô kề hợp lệ, không xuyên tường và tránh va chạm vật cản.
2. test_expectimax_returns_valid_safe_move: Expectimax chọn bước đi tiến gần goal đồng thời giữ khoảng cách an toàn.
3. test_alpha_beta_matches_minimax_decision: Cắt tỉa Alpha-Beta cho cùng quyết định với Minimax nhưng nhanh hơn.
4. test_robot_trapped_fallback: Khi bị bao vây mọi hướng, hàm trả về vị trí hiện tại (đứng yên an toàn) không crash.
"""
