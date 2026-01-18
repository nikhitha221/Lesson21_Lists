list = [1 , 4 , 7 , 3 , 9 , 0 , 12]
print("The original list is: " , list)

sum = 0
for i in list:
    sum += i

average = sum / len(list)
print("The sum is: " , sum)
print("The average is: " , average)

list.sort()

print("The minimum is: " , list[0])
print("The maximum value is: " , list[-1])