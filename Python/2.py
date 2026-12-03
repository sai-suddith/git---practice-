numbers = [4, 5, 1, 2, 1, 4, 5, 3]
frequency = {}
for val in numbers :
	if val in frequency :
		frequency[val] += 1
	else :
		frequency[val] = 1
for num , fre in frequency.items() :
	if fre == 1 :
		print(num)
		break