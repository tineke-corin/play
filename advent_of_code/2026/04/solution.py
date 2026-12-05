import re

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
#	'rgbrgbrgbr',
#	'ororororor',
#	'raroraroraro',
#	'roybroybroy',
#	'yyyyyyy',
#	'?rv',
#	'o??v???y',
#	'??bg?v??',
#	'??b?????',
#	'???',
#    'r?vo?go',
    'ggyy?',
]

def chunks(str, size):
	return [ str[0+i:size+i] for i in range(0, len(str), size)]

def matches_with_wildcards(s1, s2):
	if len(s2) < len(s1):
		s1 = s1[0:len(s2)]
	v = all(
		s1[i]==c or s2[i]=='?' or s1[i] == '?' for i, c in enumerate(s2)
	)
	return v

def all_same(chunks):
	return all(c == chunks[0] for c in chunks)

ALLOWED_CHARS = [ 'r', 'o', 'y', 'g', 'b', 'v' ]

def find_shortest_repeating_sequence(bc):
	# Trivial case, a string of all the same chars, just return the first char
	# because the shortest sequence length is 1
	if all_same(bc):
		return bc[0]

	# Simple case is where there are no question marks
	if False and '?' not in bc:
		for i in range(2, len(bc)):
			chunked = chunks(bc, i)

			# the first one is our candidate for matching
			candidate_seq = chunked[0]

			# if all the chunks are the same (the last one can be partial) then the
			# candidate is a perfect match
			non_last_chunks = chunked[0:-1]
			if all_same(non_last_chunks):
				# check that the last chunk is a partial match
				last_chunk = chunked[-1]
				if (non_last_chunks[0].startswith(last_chunk)):
					return non_last_chunks[0]

	# Now, if there are question marks ...
	# How to determine the minimum instruction length based on the number
	# of ?s.
	# -> o??v???y requires 5
	# -> ??bg?v?? requires 4
	# -> ??b????? requires 1
	# -> ?rv      requires 3 by my algo but can be done with two! vr
	# -> ???      requires 1
	# 
	distinct_chars = ALLOWED_CHARS # list(set([ c for c in bc if c != '?']))

	# if there's only one distinct char then the shortest sequence is just
	# that char alone
	if len(distinct_chars) == 1:
		return distinct_chars[0]

	matchers = {}
	for i in range(2, len(bc)+1):
		print('trying len', i)
		if (i in matchers.keys() or (i-1) in matchers.keys()):
			# we already found something shorter!
			break
		
		chunked = chunks(bc, i)

		# the first one is our candidate for matching
		candidate_seq = chunked[0]

		#print(i, qm_count, 'qms in', candidate_seq)
		all_match = all(
			matches_with_wildcards(candidate_seq, ch) for ch in chunked
		)
		if all_match and '?' not in candidate_seq:
			matchers[len(candidate_seq)] = candidate_seq
			continue
		
		qm_count = len([c for c in candidate_seq if c == '?'])
		for ix in range(qm_count):
			# re-using only characters that are already in the string should get
			# to a shorter sequence quicker
			for c in distinct_chars:
				# try replacing the ? with c and see if that makes it work
				this_candidate_seq = candidate_seq.replace('?', c, 1)
				#print('candidate', this_candidate_seq)
				# would this now match all chunks?
				all_match = all(
					matches_with_wildcards(this_candidate_seq, ch) for ch in chunked
				)
				if all_match:
					if ('?' not in this_candidate_seq):
						matchers[len(this_candidate_seq)] = this_candidate_seq
						continue
					else:
						candidate_seq = this_candidate_seq

	# if we found nothing at all, return the whole original string
	if len(matchers.values()) == 0:
		return bc
	
	#print('all possible matchers', matchers)
	min_len = min(matchers.keys())
	#s = sorted(matchers, key=len)
	return matchers[min_len]
			
# tot = 0
# for bc in lines:
# 	sequence = find_shortest_repeating_sequence(bc)
# 	print('shortest sequence for [', bc, ']', 'is [', sequence, ']', len(sequence))
# 	print('------')
# 	tot += len(sequence)

# tot = 0
# with open('input.txt', 'r') as f:
# 	for line in f:
# 		bc = line.rstrip()
# 		sequence = find_shortest_repeating_sequence(bc)
# 		print('shortest sequence for [', bc, ']', 'is [', sequence, ']', len(sequence))
# 		tot += len(sequence)

# print(tot)

lines = []
with open('input.txt', 'r') as f:
	for line in f:
		lines.append(line.rstrip())

#input = 'rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r'

input = ''.join(lines)
#print(input)

sequence = find_shortest_repeating_sequence(input)
print('shortest sequence for input is', len(sequence))
