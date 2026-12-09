test_seed = "abcde"
test_password_start = 60
test_password_length = 8

seed = "hgvrmpqj"
password_start = 1557
password_length = 16

def find_password(seed, start, length):
    current_string = seed
    min_string_length = start+length
    N = 1
    while len(current_string) < min_string_length:
        # find the N letters that start from the Nth letter
        # in the string, and copy those letters in the reverse
        # order to the end of the string.
        ch_ix = N-1
        chars = current_string[ch_ix:ch_ix+N]
        rev = chars[::-1]
        current_string = current_string+rev
        N += 1
    password = current_string[start-1:start-1+length]
    return password 

p = find_password(test_seed, test_password_start, test_password_length)
print(p)

p = find_password(seed, password_start, password_length)
print(p)

print('------------')

# how many steps required to get from len(seed) to (start+length)?
# each step adds one more char than the step before it

def find_password_2(seed, start, length):
    current_string = seed
    start += 100000000000000
    N = 1
    while N <= start:
        # find the N letters that start from the Nth letter
        # in the string, and copy those letters in the reverse
        # order to the end of the string.
        chars = current_string[0:N]
        rev = chars[::-1]
        current_string = current_string+rev

        # once those are found we can pop the first letter off
        # the front of the string, because we won't need to compare
        # against it anymore. Then on the next loop we pick the letters
        # at N=0
        current_string = current_string[1::]
        # print(N, 'chars=', chars, 'rev=', rev, 'current now=', current_string, len(current_string))

        if N+len(current_string) >= (start+length):
            break
        if N%10000 == 0:
            print(N)
        N += 1
    password = current_string[start-N-1:start-N-1+length]
    return password 

p = find_password_2(test_seed, test_password_start, test_password_length)
print(p)
assert(p == "edebcaac")
