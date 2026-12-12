num1 = int(input("體重"))
num2 = int(input("身高"))
bmi = num1 / ((num2 / 100) ** 2)
print("BMI",bmi)

if bmi >= 35:
    print("重度肥胖")
elif bmi >= 30:
    print("中度肥胖")
elif bmi >= 27:
    print("輕度肥胖")
elif bmi >= 24:
    print("過重")
elif bmi >= 18.5:
    print("健康")
else:
    print("過輕")