scores = [80, 92, 67, 75, 88, 59]
max = 0
All = 0
Ok = 0

for i in scores:
    All += i 
    if i >= 60:
        Ok += 1
    if i > max:
        max = i

print(f"總分:{All}")
print(f"及格人數:{Ok}")
print(f"最高分:{max}")