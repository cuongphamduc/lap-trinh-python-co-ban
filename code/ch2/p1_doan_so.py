# Trò chơi đoán số
import random

SO_LAN_TOI_DA = 7

so_bi_mat = random.randint(1, 100)
print("Tôi đã nghĩ một số nguyên từ 1 đến 100.")
print(f"Bạn có {SO_LAN_TOI_DA} lần đoán.")

for lan in range(1, SO_LAN_TOI_DA + 1):
    du_doan = int(input(f"Lần {lan} - bạn đoán số: "))

    if du_doan < 1 or du_doan > 100:
        print("Chỉ đoán các số từ 1 đến 100 thôi nhé.")
        continue

    if du_doan == so_bi_mat:
        print(f"Chính xác! Bạn đoán đúng sau {lan} lần.")
        break
    elif du_doan < so_bi_mat:
        print("Số bí mật LỚN hơn.")
    else:
        print("Số bí mật NHỎ hơn.")
else:
    print(f"Bạn đã hết lượt. Số bí mật là {so_bi_mat}.")
