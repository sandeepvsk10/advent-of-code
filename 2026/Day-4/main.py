def find_min_pattern_len(bc):
    bc = bc.strip()
    min_pattern_len = 0

    # With single BC row - O ? ? V ? ? ? Y
    # Min pattern length >= Unique Colors
    # gives us headstart with min length
    min_pattern_len += len(set(bc.replace("?", ""))) # ignoring '?''

    # For BC row - ? ? ? with all ? any one color can satisfy
    if min_pattern_len == 0:
        min_pattern_len = 1

    while min_pattern_len <= len(bc):

        # with our eg: we get min_pattern_len = 3 as starting point
        # and lets slice the given barcode with this len
        # as chunks now - A[O ? ?] B[V ? ?] C[? Y]
        # HERE the last chunk C can be extended till 3rd slot with '?'
        # So becomes C[? Y ?]
        chunks = []

        for i in range(0, len(bc), min_pattern_len): #spaced
            chunk = bc[i:i+min_pattern_len]
            if len(chunk) < min_pattern_len:
                chunk = chunk + ("?" * (min_pattern_len - len(chunk))) #extending with '?'
            chunks.append(chunk)


        # For a chunk we now find a possible color for each position
        # so for A, pos 1 is O, pos 2 & 3 can be all
        # will differ for B pos 1 be V, pos 2 & 3 can be all
        # the pos 1 now has two diff possibility, so we go to next min ptrn len

        # chunk A possibilities would be
        # 0: {'O'}
        # 1: {'Y'} all colors due to '?'
        # 2: {'Y'} all colors due to '?'

        # chunk B would be
        # 0: {'V'},
        # 1: {'Y'} all colors due to '?'
        # 1: {'Y'} all colors due to '?'

        # and a chunk C

        # Now doing intersection on A, B, C chunks
        # cross check if the color can be same as the next chunk on given pos
        is_pattern_length_valid = True


        for pos in range(min_pattern_len):
            # to check each pos among the chunks

            seen_colors = set() # to get a possible set for each pos (i)

            # example chunk A[O ? ?]
            for c in chunks:
                color = c[pos]
                if color != "?":
                    seen_colors.add(color)


            # if we get more than one color, then we have two unique color 
            # within the chunks pos i which makes repeatation impossible
            if len(seen_colors) > 1:
                is_pattern_length_valid = False
                break # Time to go next min length

        if is_pattern_length_valid == True:
            return min_pattern_len
        else:
            min_pattern_len += 1


with open("input.txt") as f:
    lines = f.readlines()

# Part 1
total_min_pattern_len = 0
for bc in lines:
    total_min_pattern_len += find_min_pattern_len(bc)

print(total_min_pattern_len)

# Part 2 (Thank God it was simple)
full_bc = "".join(lines).replace("\n", "")
print(find_min_pattern_len(full_bc))
