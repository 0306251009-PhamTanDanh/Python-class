gio = int(input())
if (gio<=0):
    print("Số giờ không hợp lệ")
elif 1<=gio<=2:
    phi = 5000
    print("phi: ", phi)
else :
    phi = (gio - 2 )*2000+5000
    print("phi: ", phi)