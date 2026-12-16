import os, sys
import math

def tinh_diem_tb( ds_diem ):
    tong=0
    for d in ds_diem: tong+=d
    so_luong = len(ds_diem)
    tb=tong/len(ds_diem)
    return tb

def xep_loai(diem):
    if diem>=8 :
        loai='Giỏi'
    elif diem >= 6.5:
            loai = "Khá"
    else: loai = "Trung bình"
    return loai

ds = [8.5,7.0,  9.25,6.0]
tb = tinh_diem_tb(ds)
print(f"Điểm trung bình:", round(tb,2), xep_loai(tb))
print(diem_cao_nhat)
