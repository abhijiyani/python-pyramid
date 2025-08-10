x = 1
while x <= 5:
    y = 1
    while y <= x:
        if y % 2 == 0:
            print(0, end="")
        else:
            print(1, end="")
        y += 1
    print()
    x += 1

# 1
# 10
# 101
# 1010
# 10101