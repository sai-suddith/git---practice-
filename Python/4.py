numbers = [1, 2, 3, 7, 8, 10, 11, 12, 13, 14]
seen = set(numbers)
longest = 0
for num in numbers :
	if num - 1 not in seen :
		count = 1
		while num + count in seen :
			count += 1
		longest = max(longest , count)
print(longest)