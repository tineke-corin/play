# thought process
# 
# find the shortest sequence that repeats
# starting with the first character
# c1 = bc[0]

# if c1 is a question mark, we will want to replace it with
# whatever gives the best short sequence

# for seq_len in range(1, len(bc)):
# 	seq = bc[0:seq_len]
# 	found = re.finditer(seq, bc)
# 	print(seq_len, seq, ':', [m.start() for m in found])

# # look for other occurrences of that character in the barcode
# locations = [ i for i, c in enumerate(bc) if c == c1 ]
# print(locations)

# # if there are no other occurrences of this char at all then
# # there can be no repetition - the shortest string must be the
# # whole thing
# if len(locations) == 0:
# 	return bc

# # if there are other occurrences, we need to see what's there
# next_locations = [ i+1 for i in locations ]
# print(next_locations)
# following_chars = [ c for i, c in enumerate(bc) if i in next_locations]
# print(following_chars)

# # if following_chars are all the same char then we're on the right track
# # store characters 0 and 1 as the current sequence and look at the
# # i+2-th locations
# if all_same(following_chars):
# 	# keep going, are the next following chars all the same too?
# 	pass

# if the following chars differ then we're looking for a longer sequence

lines = [
	'rgbrgbrgbr',
	'ororororor',
	'raroraroraro',
	'roybroybroy',
	'yyyyyyy',
#	'?rv',
#	'o??v???y',
#	'??bg?v??',
#	'??b?????',
#	'???',
]

def chunks(str, size):
	return [ str[0+i:size+i] for i in range(0, len(str), size)]

def all_same(chars):
	return all(c == chars[0] for c in chars)
	
def find_shortest_repeating_sequence(bc):
	if all_same(bc):
		return bc[0]

	for i in range(2, len(bc)):
		chunked = chunks(bc, i)
		# if all the chunks are the same (the last one can be partial)
		non_last_chunks = chunked[0:-1]
		if all_same(non_last_chunks):
			# check that the last chunk is a partial match
			last_chunk = chunked[-1]
			if (non_last_chunks[0].startswith(last_chunk)):
				return non_last_chunks[0]

for bc in lines:
	sequence = find_shortest_repeating_sequence(bc)
	print('shortest sequence for [', bc, ']', 'is [', sequence, ']')
	print('------')
