a = int(input())
b = int(input())
c = int(input())

if a > 0 and b > 0 and c > 0 and a + b > c and a + c >b and b + c > a:
    if a==b==c:
        print("deu")
    elif a**2 + b**2 == c**2 or a**2 + c**2 == b**2 or b**2 + c**2 == a**2:
        print("vuong")
    elif a == b or b == c or a == c:
        print("Can")
    else:
        print("thuong")
else:
    print("khong hop le")


#(1,2,3), (0,3,3) khong hop le
#(3,3,3) deu
#(3,3,4) can
#(4,5,6) thuong