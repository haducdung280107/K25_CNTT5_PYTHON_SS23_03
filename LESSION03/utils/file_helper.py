import os

def initialize_log_directory():
    print("\n------ KHỞI TẠO THƯ MỤC HỆ THỐNG ------")
    dir_name = "aviation_logs"
    if os.path.exists(dir_name):
        print("Thư mục đã tồn tại, bỏ qua bước khởi tạo")
    else:
        print(f"[SYSTEM] Thư mục '{dir_name}' chưa tồn tại. Đang tiến hành khởi tạo...")
        try:
            os.mkdir(dir_name)
            print("[SYSTEM] Tạo thư mục thành công!")
        except Exception as e:
            print(f"[SYSTEM] Có lỗi xảy ra khi tạo thư mục: {e}")