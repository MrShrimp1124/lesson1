n1 = int(input("邊1 "))
n2 = int(input("邊2 "))
n3 = int(input("邊3 "))

if (n1 + n2) > n3 or (n1 + n3) > n2 or (n2 + n3) > n1:
    print("可以")
else:
    print("無法")

