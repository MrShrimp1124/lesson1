from random import randint
a_list = [1,3,7,6,12,18]

print(f"原本list:{a_list}")
random_num = randint(0,len(a_list)-1)
print(f"抽出:{a_list.pop(random_num)}")
print(f"list:{a_list}")