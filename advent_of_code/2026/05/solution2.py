from collections import deque

# buttons_str = '[9] [*9] [/2] [1->9] [oct] [bksp]'

buttons_str = '[1->9] [0->7] [bksp] [*6] [*9] [9] [2] [oct] [/3]'

buttons = buttons_str.split(' ')

def append_button(value):
    def appender(v):
        newval = f'{v}{value}'
        return int(newval)
    return appender

def multiply_button(value):
    def multiplier(by):
        return int(value) * int(by)
    return multiplier

def divide_button(denom):
    def divider(num):
        return int(float(num) // float(denom))
    return divider

def replacer(a, b):
    def fn(v):
        s = f'{v}'
        s = s.replace(a, b)
        return int(s)
    return fn

def octifier(value):
    return int(oct(value)[2:])

def backspacer(a):
    s = f'{a}'
    chars = s[:-1]
    new_s = ''.join(chars)
    if len(new_s) > 0:
        return int(new_s)
    return 0
    
button_fn_map = {}

for b in buttons:
    instruction = [char for char in b if char != '[' and char != ']']
    if instruction[0] == '*':
        fn = multiply_button(instruction[1])
    elif instruction[0] == '/':
        fn = divide_button(instruction[1])
    elif b == '[oct]':
        fn = octifier
    elif b == '[bksp]':
        fn = backspacer
    elif len(instruction) == 1:
        fn = append_button(instruction[0])
    else:
        fn = replacer(instruction[0], instruction[-1])
    button_fn_map[b] = fn

sequences = set()
sequences.add(0)
q = deque()
q.append(0) # starting value

while q:
    current_value = q.popleft()
    
    for k in button_fn_map.keys():
        fn = button_fn_map[k]
        v = fn(current_value)
        print(v)
        if v != current_value and v <= 9999 and v not in sequences:
            q.append(v)
            sequences.add(v)

print(button_fn_map)
print('----')

distinct = set(s for s in sequences if s is not None)
print(distinct)
print(sum(distinct))

# 15333: too low
