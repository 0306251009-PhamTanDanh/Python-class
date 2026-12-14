try:
    n = int(input())
    print("Chẵn" if n % 2 == 0 else "Lẻ")
except ValueError:
    print("Cần nhập số nguyên")