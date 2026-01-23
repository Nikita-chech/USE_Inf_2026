#---------------------------
# Факторизация числа
#---------------------------
def f(x):
    dives = []
    i = 2
    while i ** 2 <= x:
        while x % i == 0:
            dives.append(i)
            x //= i
        i += 1

    if x > 1:
        dives.append(x)

    return dives

print(f(4), f(7), f(16)) 
#[4] [7] [2, 2, 2, 2]
