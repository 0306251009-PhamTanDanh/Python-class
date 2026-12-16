def tinh_diem_tb ( diem_1, diem_2, diem_3):
    return (diem_1+diem_2+diem_3)/3

def xet_dieu_kien(diem_1, diem_2, diem_3):
    tb =tinh_diem_tb(diem_1, diem_2, diem_3)
    return tb >=5 and min (diem_1, diem_2, diem_3) >= 3

d1 = float(input("Nhập điểm bài 1: "))
d2 = float(input("Nhập điểm bài 2: "))
d3 = float(input("Nhập điểm bài 3: "))

print(f"{tinh_diem_tb(d1, d2, d3):.2f}")
print("Đạt" 
      if xet_dieu_kien(d1, d2, d3)
      else "chưa đạt"
      )