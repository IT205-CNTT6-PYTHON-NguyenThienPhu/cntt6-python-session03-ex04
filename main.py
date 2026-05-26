# phần 1: phân tích và đề xuất giải pháp
# input: số lượng nhân sự (kiểu số nguyên). output: thông báo lỗi hoặc thông báo thành công
# đề xuất 2 giải pháp tạo vòng lặp:
# giải pháp 1: dùng vòng lặp while true (lặp vô tận) kết hợp lệnh break để phá vòng lặp khi nhập đúng
# giải pháp 2: tạo một biến số lượng bằng 0 ở ngoài, rồi dùng while với điều kiện <= 0 để bắt nhập lại
# so sánh: cách 1 ngắn gọn, đi thẳng vào vấn đề. cách 2 rườm rà hơn vì phải tạo thêm một biến giả lúc đầu
# chốt lựa chọn: mình chọn cách 1. với sinh viên mới học, tư duy "cứ lặp mãi mãi, nhập đúng thì phá cửa chui ra bằng break"

print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")

while True:
    new_staff_count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    
    if new_staff_count <= 0:
        print("Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0")
    else:
        print("Đã ghi nhận yêu cầu cấp phát tài sản cho")
        print("--- CHƯƠNG TRÌNH KẾT THÚC ---")
        break