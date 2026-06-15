# from math import * # Import bừa bãi gây ô nhiễm bộ nhớ
# import os
# import datetime

# # Dữ liệu giả lập các chuyến xe đẩy về từ tổng đài
# shipments = [
#     {"id": "TRK-001", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 10.8231, "to_lon": 106.6297, "depart": "2026-06-10 08:00:00", "deadline": "2026-06-11 12:00:00"}, # Đúng chuẩn
#     {"id": "TRK-002", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 16.0544, "to_lon": 108.2022, "depart": "2026-06-10 09:30:00", "deadline": "2026-06-10 15:00:00"}, # Quá hạn ETA
# ]

# # Code tính toán dồn cục, biến đặt tên khó hiểu
# for s in shipments:
#     # 1. Tính toán khoảng cách (Công thức đơn giản hóa của dev cũ gây sai số)
#     # Rõ ràng bị trùng lặp hoặc che mờ nếu có hàm trùng tên từ 'import *'
#     x = s["to_lat"] - s["from_lat"]
#     y = s["to_lon"] - s["from_lon"]
#     d = sqrt(x**2 + y**2) * 111 # Quy đổi thô sơ ra km
    
#     # 2. Tạo thư mục lưu log giao hàng
#     # Code này sẽ văng lỗi FileExistsError nếu thư mục 'logs' đã có sẵn trên máy
#     os.mkdir("logs") 
    
#     # 3. Tính toán thời gian
#     dep_time = datetime.datetime.strptime(s["depart"], "%Y-%m-%d %H:%M:%S")
#     # Giả định xe chạy vận tốc cố định 60km/h
#     hours_needed = d / 60
#     eta = dep_time + datetime.timedelta(hours=hours_needed)
    
#     print(f"Xe {s['id']} - KC: {d:.2f}km - ETA: {eta}")

# # anti_pattern vì nó xung đột tên hàm / biến  và khó kiểm tra 
# # import an toàn thì import math xong khái báo biến distance = math.sqrt
# # để tạo package cần có file _init_ vai trò đánh dấu thư mục và cho phep import module bên trong 
# #  sơ đồ rikkei_logistics/
# # │
# # ├── main.py
# # │
# # ├── core/
# # │   ├── __init__.py
# # │   ├── geo_calculator.py
# # │   └── time_estimator.py
# # │
# # ├── utils/
# # │   ├── __init__.py
# # │   └── file_helper.py
# # │
# # └── logs/
from datetime import datetime

from ile_helper import create_log_dir
from geo_calculator import calculate_distance
from time_estimator import predict_eta


shipments = [
    {
        "id": "TRK-001",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 10.8231,
        "to_lon": 106.6297,
        "depart": "2026-06-10 08:00:00",
        "deadline": "2026-06-11 12:00:00"
    },
    {
        "id": "TRK-002",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 16.0544,
        "to_lon": 108.2022,
        "depart": "2026-06-10 09:30:00",
        "deadline": "2026-06-10 15:00:00"
    }
]


def main():
    print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")

    create_log_dir("logs")

    print(
        "[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công."
    )

    print("-" * 75)

    for shipment in shipments:

        distance = calculate_distance(
            shipment["from_lat"],
            shipment["from_lon"],
            shipment["to_lat"],
            shipment["to_lon"]
        )

        eta = predict_eta(
            shipment["depart"],
            distance
        )

        deadline = datetime.strptime(
            shipment["deadline"],
            "%Y-%m-%d %H:%M:%S"
        )

        print(f"[CHUYẾN XE {shipment['id']}]")

        print(
            f" + Khoảng cách vận chuyển: "
            f"{distance:.2f} km"
        )

        print(
            f" + Thời gian khởi hành: "
            f"{shipment['depart']}"
        )

        print(
            f" + Dự kiến cập bến (ETA): "
            f"{eta.strftime('%Y-%m-%d %H:%M:%S')}"
        )

        if eta <= deadline:
            print(
                " + Trạng thái: "
                "🟢 AN TOÀN "
                "(Kịp tiến độ trước deadline)"
            )
        else:
            print(
                f" + Trạng thái: "
                f"🔴 CẢNH BÁO "
                f"(Trễ hạn! Deadline yêu cầu lúc "
                f"{deadline.strftime('%H:%M:%S')})"
            )

        print()

    print("=" * 56)


if __name__ == "__main__":
    main()