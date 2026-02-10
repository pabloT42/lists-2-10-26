temp  = []
num = 0
kcode = False

while kcode != True:
    answer = int(input("What's the tempature?: "))
    if answer == 999:
        kcode = True
    else:
        temp.append(answer)
        if answer < 32:
            num += 1
        
print(temp)
temp.sort()
print("Your lowest tempature was", temp[0])
print("Your highest tempature was", temp[-1])
print("You had", num, "freezing tempatures.")
    
