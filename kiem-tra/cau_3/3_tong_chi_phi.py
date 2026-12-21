import hinh_hoc
#giam_gia = lambda tong * (1- 10%):

try:
    a = input("nhap a:")
    b = input("nhap b:")
    c = input("nhap c:")
except Exception:
    print("loi")
else:
    if(hinh_hoc.la_hinh_thang(a,b,c)):
        chu_vi, dien_tich =hinh_hoc.tinh_hinh_thang(a,b,c)
        hinh_hoc.tinh_chi_phi( chu_vi, dien_tich, gia_vien=40000, gia_gach=90000)
