dong = [input().strip() for _ in range(3)]
if any(d not in ("True", "False") for d in dong):
    print("Dữ liệu không hợp lệ")
else:
    thanh_vien, da_tra_phi, quan_tri = [d == "True" for d in dong]
    if (thanh_vien and da_tra_phi) or quan_tri:
        print("Truy cập được phép")
    else:
        print("Không được phép truy cập")