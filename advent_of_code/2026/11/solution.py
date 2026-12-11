import re

acc = 2026

with open('test_input.txt', 'r') as f:
    for instruction in f:
        instruction = instruction.rstrip()
        print(instruction)
        conditional = re.search(r"^(.*) if acc (.*)$", instruction)
        # print(conditional)

        if conditional is not None:
            condition = conditional.groups()[1]
            limit_match = re.search(r"^[<>]? ([-+]?\d+)$", condition)
            limit = int(limit_match.groups()[0])

            instr = conditional.groups()[0]
            sub = re.search(r"([+-]?\d*) [-] acc", instr)
            if sub is not None:
                value = int(sub.groups()[0])
            add = re.search(r"acc [+] ([+-]?\d*)", instr)
            if add is not None:
                value = int(add.groups()[0])

            if condition[0] == '<' and acc < limit:
                # we need to do the thing
                if add is not None:
                    acc += value
                    print(instruction, ': added', value, acc)
                elif sub is not None:
                    acc = value - acc
                    print(instruction, ': subtracted from', value, acc)
                
            elif condition[0] == '>' and acc > limit:
                # we need to do the thing
                print(f'must do the thing {add} {sub}')
                if add is not None:
                    acc += value
                    print(instruction, ': added', value, acc)
                elif sub is not None:
                    acc = value - acc
                    print(instruction, ': subtracted from', value, acc)
        else:
            # there's no condition, we just need to do the thing
            sub = re.search(r"^acc = ([+-]?\d+) [-] acc", instruction)
            # print('sub', sub)
            if sub is not None:
                value = int(sub.groups()[0])
            add = re.search(r"^acc = acc [+] ([+-]?\d*)", instruction)
            # print('add', add)
            if add is not None:
                value = int(add.groups()[0])
            if add is not None:
                acc += value
                print(instruction, ': added', value, acc)
            elif sub is not None:
                acc = value - acc
                print(instruction, ': subtracted from', value, acc)

print(acc)
