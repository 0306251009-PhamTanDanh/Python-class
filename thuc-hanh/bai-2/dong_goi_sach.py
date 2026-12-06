so_sach = int(input("số sách: "))
suc_chua = int(input("sức chưa: "))
thung_day = so_sach // suc_chua
sach_le = so_sach % suc_chua
print (thung_day, sach_le, sach_le > 0 and thung_day > 0)
#bởi vì có 4 cuốn sách nhưng mà một thùng chưa đầy tới 5 cuốn theo hàm thì sách lẻ = 4 nên mới cần thêm một thùng nữa
# 23 5 : 4 3 (true true = true )
# 20 5 : 4 0 (false true = false)
# 4 5  : 0 4 (true false = false)