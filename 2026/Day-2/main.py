waypoint = "roygbv"
waypoint_positions = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}

with open("input.txt") as f:
	program = f.read().strip()
	program = 'r'+program


def calculate_distance(program):
	distance_travelled = 0

	for i in range(len(program)-1):
		current_wp_color = program[i]
		next__wp_color = program[i+1]
		current_position = waypoint_positions.get(current_wp_color)
		next_position = waypoint_positions.get(next__wp_color)

		if current_position < next_position:
			steps = next_position-current_position
		elif current_position > next_position:
			steps = 6 - (current_position-next_position)
		else:
			steps = 6
	
		distance_travelled += steps
	return distance_travelled


# part 1
print(calculate_distance(program))

# part 2 - noticed the pattern where we can sort the waypoints
# based off of its distance from 'r' which is the positions dict
# but keeping 'r' as priority so (6-x)%6 will help us with this
rearraged_program = sorted(program, key = lambda wp: (6 - waypoint_positions.get(wp)) % 6)
print(calculate_distance(rearraged_program))




