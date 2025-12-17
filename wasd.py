dividers = []

def find_dividers(n: int, dividers:list):
    if n == 1:
        dividers.append(1)
        return dividers
    else:
        for i in range(2, int(n + 1)):
            if n % i == 0:
                dividers.append(i)
                return find_dividers(n / i, dividers)

dividers = find_dividers(666, dividers)
print(dividers)