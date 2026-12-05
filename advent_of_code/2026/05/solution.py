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
appenders = []

for b in buttons:
    instruction = [char for char in b if char != '[' and char != ']']
    print(b, instruction)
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
        appenders.append(fn)
    else:
        fn = replacer(instruction[0], instruction[-1])
    
    button_fn_map[b] = fn

print(button_fn_map)
print('----')
sequences = []

# zero presses is just zero
sequences.append(0)

current_value = 0

# The only button that can start off a sequence is the append button
# so the only one-press sequence that's possible is just to press it
for a in button_fn_map.keys():
    fn = button_fn_map[a]
    res = fn(current_value)
    print(res, ':', a)
    sequences.append(res)

    # Now do all possible two-press sequences, i.e. the appender
    # has been pressed once and now we can press any other button
    for b in button_fn_map.keys():
        if res <= 9 and b == '[bksp]':
            continue
        fn = button_fn_map[b]
        v = fn(res)
        sequences.append(v)
        print(v, ':', a, b)

        # Now add possible third presses
        for c in button_fn_map.keys():
            if v <= 9 and b == '[bksp]':
                continue
            fn = button_fn_map[c]
            v2 = fn(v)
            sequences.append(v2)
            print(v2, ':', a, b, c)

distinct = set(s for s in sequences if s is not None)
print(distinct)
print(sum(distinct))

# 15333: too low
