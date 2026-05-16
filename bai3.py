number = int(input("Nhập vào một số nguyên: "))
if number % 3 == 0 and number % 5 == 0:
    print("Số vừa nhập là số chia hết cho cả 3 và 5")
elif number % 3 == 0:
    print("Số vừa nhập là số chia hết cho 3")
elif number % 5 == 0:
    print("Số vừa nhập là số chia hết cho 5")
else:
    print("Số vừa nhập không chia hết cho cả 3 và 5")