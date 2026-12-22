

try:
    n = int(input("Nhap so nguyen n: "))
except ValueError:
    print("Du lieu khong hop le")
else:
    if(n < 100 or n >999):
        
        print("Du  lieu khong hop le")
    else:
        tam1= n //10
        tam2= n //100
        so1= n % 10
        so2= tam1 % 10
        so3= tam2 % 10
        tong = so1 + so2 + so3
        dao = so1*100 + so2*10 +so3

        if (n==dao):
            print(n)
            print(dao)
            print(tong)
            print("True")
        else:
            print(n)
            print(dao)
            print(tong)
            print("False") 