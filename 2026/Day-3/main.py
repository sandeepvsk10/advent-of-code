forest = []
with open("input.txt") as f:
    for row in f:
        forest.append(row.strip())


# Assuming v1,v2,v3,v4 to be points of a square
v12 = [] # have our [v1]-d-[v2] as {(v1,v2): d}
for i in range(len(forest)):
	# finding v1, v2 in a row e.g v1 (0,0), v2 (0,4)
	# so [v1]-d-[v2]; d will be distance
	# with this d we can directly check [v3], [v4]
	# by sort of v1[0] + 4, v2[0] + 4 gives 
	# v3 (4,0), v4 (4,4)
	# and a look up to check if this has trees
	# will tell us its a square or nahh
	for j in range(len(forest[i])):
		if forest[i][j] == '#':
			v1 = (i,j)

			for k in range(j+1, len(forest[i])):
				if forest[i][k] == '#':
					v2 = (i, k)
					v12.append({(v1, v2) : v2[1]-v1[1]})

squares=0
for i in v12:
	# looping through our v12 pairs

	for k, v in i.items():
		v1, v2 = k
		d = v

		# so this is the 15th line logic
		v3 = (v1[0] + d, v1[1])
		v4 = (v2[0] + d, v2[1])

		# check if its within the y axis limit
		if (v3[0] < len(forest)) and (v4[0] < len(forest)):

			# if v3, v4 has trees (#) we append the count
			if forest[v3[0]][v3[1]] == '#' and forest[v4[0]][v4[1]] == '#':
				squares += 1

print(squares)

# part 2
# Hell naaawww




