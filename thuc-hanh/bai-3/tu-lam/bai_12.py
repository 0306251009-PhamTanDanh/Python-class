diem = float(input())
vang = int(input())
if not (0<=diem<=10) and (vang >=0):
    print("Dữ liệu không hợp lệ")
elif diem>=9 and vang ==0:
    print ("Học Bổng A")
elif diem>=8 and vang <2:
    print ("Học Bổng B")
else :
    print ("Chưa đạt")