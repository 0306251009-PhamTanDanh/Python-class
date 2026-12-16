def tinh_gia_ve(tuoi, gia_goc=80000):
    if tuoi < 12 :
        return gia_goc * 50 // 100
    elif tuoi >=60 :
        return gia_goc * 70 // 100
    else :
        return gia_goc
    
tuoi =   int(input("Tuổi: "))
gia_nhap = int(input ("Giá vé : "))

print (tinh_gia_ve(tuoi))
print (tinh_gia_ve(tuoi, gia_nhap))