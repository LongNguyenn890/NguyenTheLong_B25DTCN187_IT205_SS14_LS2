# Biến total_points đang là biến toàn cục vì được đặt ở ngoài hàm
# UnboundLocalError: local variable 'total_points' referenced before assignment xảy ra khi Python cố sử dụng một biến cục bộ trước khi biến đó được gán giá trị.
# Nếu muốn đọc biến total_points bên trong hàm thay vì gán thifchuowng trình không bị lỗi

# Biến toàn cục lưu tổng điểm hiện tại của khách hàng
total_points = 100

# Hàm cộng điểm thưởng
def add_reward_points(points_earned, old_points = total_points):
    # Cố gắng lấy tổng điểm cũ cộng thêm điểm mới
    new_total_points = old_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")
    return new_total_points

# Khách mua hàng được thưởng 50 điểm
total_points = add_reward_points(50)

# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", total_points)