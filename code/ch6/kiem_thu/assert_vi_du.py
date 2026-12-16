def diem_trung_binh(ds_diem: list[float]) -> float:
    return sum(ds_diem) / len(ds_diem)


assert diem_trung_binh([8, 6]) == 7
assert diem_trung_binh([10]) == 10
print("Hai phép thử đầu đã qua")

assert diem_trung_binh([7, 8]) == 7, "Trung bình của 7 và 8 phải là 7.5"
print("Dòng này không bao giờ được in")
