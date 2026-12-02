# Sản phẩm Mục 2.5: Chương trình tích hợp observation_record.py (v2)
from datetime import datetime

ma_quan_sat = input("Nhập mã quan sát: ")
dai_luong = input("Nhập tên đại lượng: ")
gia_tri_do = float(input("Nhập giá trị đo: "))
don_vi = input("Nhập đơn vị: ")
observer = input("Nhập người quan sát: ")

thoi_diem = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(f"Mã quan sát    : {ma_quan_sat}")
print(f"Đại lượng      : {dai_luong}")
print(f"Giá trị        : {gia_tri_do:.2f} {don_vi}")
print(f"Người quan sát : {observer}")
print(f"Thời điểm      : {thoi_diem}")
