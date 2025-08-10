x = 1
counter = 1
while x <= 4:
    y = 1
    while y <= x:
        print(counter, end="")
        counter += 1
        y += 1
    print()
    x += 1


# 1
# 23
# 456
# 78910
