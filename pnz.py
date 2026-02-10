mix = [50,70,-80,69,-89,0, 56, 0, 90, -55,0,-77,88,-9,0]
zero = 0
pos = []
negative = []

for i in range(15):
    if mix[i] > 0:
        pos.append(mix[i])
        
    elif mix[i] < 0:
        negative.append(mix[i])
        
    else:
        zero += 1
        
print(pos)
print(negative)
print(zero)
