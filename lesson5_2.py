#n = int(input("數字"))
#print("偶數" if n % 2 == 0 else "奇數")
m = int(input("消費金額 "))
v = input("是否為會員？(y/n) ")

if m >= 1000:
    if v == "y":
        print("支付"+ str(m * 0.8))
    else:
        print("支付"+ str(m * 0.9))
elif v == "y":
    print("支付"+ str(m * 0.95))
else:
    print("支付"+ str(m))