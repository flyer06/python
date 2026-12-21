def sumnumbers(n):

    if n == 0:
        return 0

    else:
        return n + sumnumbers(n - 1)


result = sumnumbers(5)

print("Sum =", result)
