distribution = {}
with open("input.txt") as f:
	for x in f:
		if int(x) in distribution:
			distribution[int(x)] += 1
		else:
			distribution[int(x)] = 1

res = sorted(distribution, key=distribution.get, reverse=True)
print(res[0]*res[1]*res[2])
print(res[-1]*res[-2]*res[-3])

