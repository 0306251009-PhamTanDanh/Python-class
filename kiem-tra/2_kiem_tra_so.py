import math
def la_so_nguyen_to(n):
    if(n==2 or n== 3 or n==5 or n==7):
         print("True")
    elif(n % 2 ==0 or n%3== 0 or n%5==0 or n%7==0):
                print("True")
    else:
                print("False")

def la_so_chinh_phuong(n):
    if ( n == math.sqrt(n*n) ):
        print("True")
    else:
        print("False")

try:
    n = int(input("Nhap so nguyen n "))
except ValueError:
    print("Fasle")
else:
    if(n>=2 and n<=100):
        la_so_chinh_phuong(n)
        la_so_nguyen_to(n)
    else:
        print("False")