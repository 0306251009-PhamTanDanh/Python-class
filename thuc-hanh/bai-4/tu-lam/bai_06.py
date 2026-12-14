try:
    a = float(input())
    b = float(input())
    c = float(input())
except ValueError:
    print("Cần nhập số")
else:
    if not (a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a):
        print("Không hợp lệ")
    else:
        x, y, z = sorted([a, b, c])   # z là cạnh lớn nhất
        if a == b == c:
            print("Đều")
        elif abs(z**2 - (x**2 + y**2)) < 0.0001:
            print("Vuông cân" if x == y else "Vuông")
        elif a == b or b == c or a == c:
            print("Cân")
        else:
            print("Thường")