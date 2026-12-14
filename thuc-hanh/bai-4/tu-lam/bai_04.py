try:
    d = float(input())
    if d < 0 or d > 100:
        print("Điểm không hợp lệ")
    elif d >= 90:
        print("Xuất sắc")
    elif d >= 80:
        print("Giỏi")
    elif d >= 70:
        print("Khá")
    elif d >= 50:
        print("Trung bình")
    else:
        print("Yếu")
except ValueError:
    print("Cần nhập số")