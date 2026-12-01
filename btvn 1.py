import datetime
import math
import random

# 1. Nhận đầu vào
von_ban_dau = float(input("Nhập số vốn ban đầu (triệu VND, ví dụ 500): "))
so_nam = int(input("Nhập số năm dự kiến nghỉ hưu (ví dụ 20): "))

# 2. Tính thời gian chính xác ngày đáo hạn sổ hưu trí
ngay_lap = datetime.datetime.now()
# Sử dụng timedelta (365.25 ngày/năm để tính cả năm nhuận) hoặc replace năm
try:
  ngay_dao_han = ngay_lap.replace(year=ngay_lap.year + so_nam)
except ValueError:
  # Xử lý trường hợp ngày lập rơi vào 29/02 năm nhuận
  ngay_dao_han = ngay_lap.replace(
      year=ngay_lap.year + so_nam, month=2, day=28
  )

# 3. Thực hiện mô phỏng Monte Carlo chạy 10 kịch bản thị trường khác nhau
ket_qua_cac_kich_ban = []

for kich_ban in range(1, 11):
  tai_san = von_ban_dau
  for nam in range(so_nam):
    # Giả định lợi suất thị trường mỗi năm biến động ngẫu nhiên từ -2% đến +12%
    loi_suat = random.uniform(-0.02, 0.12)
    tai_san = tai_san * (1 + loi_suat)

  ket_qua_cac_kich_ban.append(tai_san)

# Tìm tài sản thấp nhất và cao nhất (kết hợp làm tròn bằng thư viện math nếu cần)
tai_san_thap_nhat = min(ket_qua_cac_kich_ban)
tai_san_cao_nhat = max(ket_qua_cac_kich_ban)

# 4. In ra màn hình biên lai báo cáo
print("\n" + "=" * 45)
print("        BIÊN LAI BÁO CÁO KẾ HOẠCH HƯU TRÍ")
print("=" * 45)
print(f"Ngày lập kế hoạch   : {ngay_lap.strftime('%d/%m/%Y %H:%M:%S')}")
print(f"Ngày đáo hạn hưu trí: {ngay_dao_han.strftime('%d/%m/%Y')}")
print("-" * 45)
print(
    f"Tài sản thấp nhất (10 kịch bản): {tai_san_thap_nhat:,.2f} triệu VND"
    f" (Làm tròn xuống: {math.floor(tai_san_thap_nhat):,})"
)
print(
    f"Tài sản cao nhất (10 kịch bản) : {tai_san_cao_nhat:,.2f} triệu VND"
    f" (Làm tròn lên: {math.ceil(tai_san_cao_nhat):,})"
)
print("=" * 45)
