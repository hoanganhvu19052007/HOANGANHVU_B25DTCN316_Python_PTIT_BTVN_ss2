number = int(input("Nhập vào một số kiểm tra đối xứng: "))
original = number
reversed_num = 0
while number > 0:
    digit = number % 10
    reversed_num = reversed_num * 10 + digit
    number = number // 10

if original == reversed_num:
    print("Số vừa nhập là số đối xứng")
else:
    print("Số vừa nhập không là số đối xứng")
