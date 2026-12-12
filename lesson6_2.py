scores = [88,92,75,65,100]
print(f"最高分:{max(scores)}")
print(f"最低分:{min(scores)}")
print(f"平均:{sum(scores)/len(scores)}")
scores.sort(reverse=True)
print(f"前三高:{scores[:3]}")