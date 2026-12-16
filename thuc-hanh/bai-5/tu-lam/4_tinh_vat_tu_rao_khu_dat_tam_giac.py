import math

a = float(input("nhập độ dài cạnh a: "))
b = float(input("nhập độ dài cạnh b: "))
c = float(input("nhập độ dài cạnh c: "))

def la_tam_giac (a, b,c ):
    if a <= 0 or b <= 0 or c<=0:
        return False 
    return a +b > c and a+c>b and b +c >a

def tinh_khu_dat(a,b,c):
    chu_vi = a+b+c
    p = chu_vi/2
    dien_tich = math.sqrt(p *( p - a) *( p - b)* ( p - c))
    return chu_vi, dien_tich

def tinh_so_cuon (chu_vi, do_dai_cuon =10):
    return math.ceil(chu_vi/do_dai_cuon)

if la_tam_giac(a,b,c):
    chu_vi, dien_tich = tinh_khu_dat(a,b,c)
    print(f"{chu_vi:.2f}")
    print(f"{dien_tich:.3f}")
    print(tinh_so_cuon(chu_vi))
else:
    print("Không phải tam giác")