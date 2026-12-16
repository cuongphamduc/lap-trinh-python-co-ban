# Tính điểm tổng kết học phần và in phiếu điểm
print("=== TÍNH ĐIỂM HỌC PHẦN ===")
ho_ten = input("Họ tên sinh viên: ").strip().title()
diem_cc = float(input("Điểm chuyên cần (10%): "))
diem_gk = float(input("Điểm giữa kỳ (30%): "))
diem_ck = float(input("Điểm cuối kỳ (60%): "))

diem_tk = 0.1 * diem_cc + 0.3 * diem_gk + 0.6 * diem_ck
ket_qua = "Đạt" if diem_tk >= 4.0 else "Không đạt"

print()
print("-" * 32)
print(f"{'PHIẾU ĐIỂM':^32}")
print("-" * 32)
print(f"{'Sinh viên':<16}{ho_ten:>16}")
print(f"{'Chuyên cần':<16}{diem_cc:>16.1f}")
print(f"{'Giữa kỳ':<16}{diem_gk:>16.1f}")
print(f"{'Cuối kỳ':<16}{diem_ck:>16.1f}")
print("-" * 32)
print(f"{'Tổng kết':<16}{diem_tk:>16.2f}")
print(f"{'Kết quả':<16}{ket_qua:>16}")
