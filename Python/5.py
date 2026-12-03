text = "swiss"
seen = {}
for char in text :
	if char in seen :
		seen[char] += 1
	else :
		seen[char] = 1
for letter , num in seen.items() :
	if num == 1 :
		print(letter)
		break