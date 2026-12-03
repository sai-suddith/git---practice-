numbers = [7, 3, 5, 3, 2, 7, 4, 5]
seen = set()
for val in numbers :
	if val in seen :
		print(val)
		break
	else :
		seen.add(val)