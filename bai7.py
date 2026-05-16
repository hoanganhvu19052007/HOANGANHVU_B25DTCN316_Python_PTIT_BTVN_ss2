a = int(input("Nhập a: "))
b = int(input("Nhập b: "))
c = int(input("Nhập c: "))

if a + b > c and a + c > b and b + c > a:
    print("Là 3 cạnh tam giác")
else:
    print("Không phải 3 cạnh của tam giác")