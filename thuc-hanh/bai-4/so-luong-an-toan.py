try:
    so_luong = int(input())
except ValueError:
    print("can nhap so nguyen")
else:
    if so_luong >=0:
        print("Da nhan: ", so_luong)
    else:
        print("so luong phai khong am")