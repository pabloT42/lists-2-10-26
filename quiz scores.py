scores = [50,70,80,69,89, 99, 56, 88, 90, 55]

num = 0

print(scores)

for i in range(10):
    if scores[i] < 70:
        scores[i] += 5
        num += 1
        
print(scores)
print(num)
