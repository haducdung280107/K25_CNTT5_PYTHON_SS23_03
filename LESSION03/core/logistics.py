import math
flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120}, # Hà Nội - TP.HCM
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}   # Hà Nội - Vinh
]
def show_devices():
    print("\n------ DANH SÁCH CHUYẾN BAY & HẬU CẦN ------")
    if len (flights)==0:
        print("danh sách rỗng")
        return
    for index,item in enumerate(flights,start=1):
        water_boxes=math.ceil(item["passengers"]/10)
        print(f"{index}.Mã:{item["flight_id"]} |KHởi hành:{item["depart_time"]}| Số khánh:{item["depart_time"]}|Dự phòng:{water_boxes} thùng nước.")

