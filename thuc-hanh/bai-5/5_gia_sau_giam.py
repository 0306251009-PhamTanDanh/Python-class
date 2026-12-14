def gia_sau_giam (gia, phan_tram):
    if(gia < 0 or not (0 <= phan_tram <= 100)):
        return None
    return gia * (1-phan_tram/100)

gia = float(input("nhap gia: "))
phan_tram = float(input("nhap phan tram: "))
ket_qua = gia_sau_giam(gia, phan_tram)

if(ket_qua is None):
    print("Ko hop le")
else:
    print(f"{ket_qua:.0f}")