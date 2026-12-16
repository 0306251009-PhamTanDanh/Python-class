tong_sp = int(input("Nhập tổng số sản phẩm: "))
so_loi = int(input("Nhập số sản phẩm lỗi: "))
def pha_tich_lo_hang(tong_sp, so_loi):
    so_dat = tong_sp - so_loi
    ty_le_loi = so_loi * 100 / tong_sp
    dat_yc = ty_le_loi <=5
    return so_dat, ty_le_loi, dat_yc

so_dat, ty_le_loi, dat_yc = pha_tich_lo_hang(tong_sp, so_loi)

print(so_dat)
print(f"{ty_le_loi:.2f}%")
if dat_yc:
    print("Đạt yêu cầu")
else :
    print ("Không đạt yêu cầu")
