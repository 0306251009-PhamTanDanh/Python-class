nam = int(input())
nhuan = (nam%400 ==0) or (nam % 4 ==0 and nam % 100 !=0)
if nhuan:
    print("nam nhuan")
else :
    print("khong nhuan")

# 2000 chia het cho 400 con ve 2 do 2000 cung chia het cho 100 hay vi !=0
# 1900 ko chia het cho 400 con ve 2 chia het cho 4 va khong chia het cho 100 nen dung dieu kien