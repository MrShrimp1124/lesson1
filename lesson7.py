name = input("建立帳號:")
num = input("建立密碼:")
false = 0
right = 0

for i in range(3):
    if not right > 0:
        name_in = input("輸入帳號:")
        num_in = input("輸入密碼:")
        
        if num_in == num and name_in == name:
            right = i
        else:
            print(f"錯誤！剩餘{2-i}次機會")
            false += 1

if false >= 3:
    print(f"輸入錯誤{false}次，已鎖定！")
else:
    print(f"密碼正確！")