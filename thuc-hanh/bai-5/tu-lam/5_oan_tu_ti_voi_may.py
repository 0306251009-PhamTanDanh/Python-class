import random

lua_chon = ["Keo", "Bua", "Bao"]
ten_hien_thi = {"Keo": "Keo", "Bua":"Bua","Bao":"Bao" }
thang = {("Keo", "Bao"), ("Bua", "Keo"),("Bao", "Bua")}
nguoi = input("Nhập thứ bạn muốn ra: ").strip()

def may_chon():
    return random.choice(lua_chon)

def xac_dinh_ket_qua( nguoi, may):
    if nguoi == may:
        return "i Drawwwwww"
    if (nguoi, may) in thang:
        return "Nah i'd Win"
    return "Loser"

if nguoi not in lua_chon:
    print("Không hợp lệ")
else : 
    may = may_chon()
    print (f"Máy chọn : {may}")
    print (xac_dinh_ket_qua(nguoi,may))