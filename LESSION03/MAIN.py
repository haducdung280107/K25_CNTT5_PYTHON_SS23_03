from core.logistics import show_devices
from core.helperfunction import add_new_flight
from utils.time_helper import calculate_eta
from utils.file_helper import initialize_log_directory
flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120}, # Hà Nội - TP.HCM
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}   # Hà Nội - Vinh
]
def display_menu():
    print("===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
    print("1. Hiển thị lịch trình và Thống kê hậu cần")
    print("2. Tiếp nhận chuyến bay mới")
    print("3. Tính thời gian hạ cánh dự kiến (ETA)")
    print("4. Khởi tạo thư mục lưu trữ log hệ thống")
    print("5. Thoát chương trình")
while True:
    display_menu()
    try:
        choice=int(input("Nhập lựa chọn của bạn: "))
    except ValueError:
        print("chức năng không hợp lệ")
        continue
    match choice:
        case 1:
            show_devices()
        case 2:
            add_new_flight(flights)
        case 3:
            calculate_eta(flights)
        case 4:
            initialize_log_directory(flights)
        case 5:
            break
        case _:
            print("Lựa chọn không hợp lệ")