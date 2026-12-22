import math
def la_hinh_thang(a,b,c):
    if( a> b > 0 or c > (a - b)/2 ):
        print("True")
    else:
        print("False")

def tinh_hinh_thang(a,b,c):
     P = a+b +2*c
     h = math.sqrt((c*c-((a-b/2)*(a-b/2))))
     S = (a+b) *h /2

def tinh_chi_phi( chu_vi, dien_tich, gia_vien=40000, gia_gach=90000):
    chi_phi = dien_tich*gia_gach + chu_vi*gia_vien