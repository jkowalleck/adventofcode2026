with open('input.txt') as f:
    inp = f.readlines()

pw_seed = inp[0].strip()[6:]
pw_start = int(inp[1].strip()[16:])
pw_len = int(inp[2].strip()[17:])

print(
    repr(pw_seed),
    repr(pw_start),
    repr(pw_len),
)

pw = pw_seed
step = 0
while len(pw) <= pw_start + pw_len:
    step += 1
    pw += pw[step - 1: 2 * step - 1][::-1]
    print(step, len(pw), pw)

print('-' * 20)
print(pw[pw_start - 1: pw_start + pw_len - 1])
