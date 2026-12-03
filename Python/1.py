numbers = [12, 45, 23, 45, 67, 12, 67, 34]
highest = 0
second = 0
for val in numbers :
	if val > highest :
		second = highest
		highest = val
	elif val < highest and val > second :
		second = val


numbers_1 = [-20, -5, -12, -2]
highest_1 = numbers_1[0]
second_1 = float("-inf")
for val_1 in numbers_1[1 : ] :
	if val_1 > highest_1 :
		second_1 = highest_1
		highest_1 = val_1
	elif val_1 < highest_1 and val_1 > second_1 :
		second_1 = val_1
print(second)
print(second_1)



numbers_2 = [-8, -3, -8, -5, -3, -10]
highest_2 = numbers_2[0]
second_2 = float("-inf")
for val_2 in numbers_2[1 : ] :
	if val_2 > highest_2 :
		second_2 = highest_2
		highest_2 = val_2
	elif val_2 < highest_2 and val_2 > second_2 :
		second_2 = val_2
print(second_2)