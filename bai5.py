number = int(input("Nhập vào một số nguyên: "))
total = 1
for i in range(1, number + 1):
    total = total * i
print("Giai thừa của", number, "là:", total)