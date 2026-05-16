a = int(input("Nhập a: "))
b = int(input("Nhập b: "))

for n in range(a, b + 1):
    if n > 1:
        la_nguyen_to = True

        for i in range(2, n):
            if n % i == 0:
                la_nguyen_to = False
                break

        if la_nguyen_to:
            print(f"Số {n} nằm trong khoảng từ {a} đến {b} là số nguyên tố")