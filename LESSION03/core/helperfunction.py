from datetime import datetime

def check_duplicate_id(flight_id, flight_list):
    cleaned_id = flight_id.strip().upper()
    for flight in flight_list:
        if flight["flight_id"].strip().upper() == cleaned_id:
            return True
    return False
def add_new_flight(flight_list):
    print("\n------ TIẾP NHẬN CHUYẾN BAY MỚI ------")
    flight_id = input("Nhập mã chuyến bay: ").strip().upper()
    if check_duplicate_id(flight_id, flight_list):
        print(f">> Lỗi: Mã chuyến bay {flight_id} đã tồn tại! Không thể thêm mới.")
        return
    while True:
        try:
            passengers = int(input("Nhập số lượng hành khách: "))
            if passengers < 0:
                print("Số lượng hành khách không được âm. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ cho số hành khách.")
    while True:
        depart_time_str = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ").strip()
        try:
            datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
            break  
        except ValueError:
            print("Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
            return  
    while True:
        try:
            duration_min = int(input("Nhập số phút bay: "))
            if duration_min <= 0:
                print("Thời gian bay phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ cho số phút bay.")
    new_flight = {
        "flight_id": flight_id,
        "passengers": passengers,
        "depart_time": depart_time_str,
        "duration_min": duration_min
    }
    flight_list.append(new_flight)
    print(f">> Thêm chuyến bay {flight_id} thành công!")