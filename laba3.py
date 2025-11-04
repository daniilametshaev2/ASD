x = int(input("Введите число x: "))

result = set()  #множество, чтобы числа не дублировались

k = 0
while 3**k <= x:
    val3 = 3**k
    l = 0
    while val3 * (5**l) <= x:
        val35 = val3 * (5**l)
        m = 0
        while val35 * (7**m) <= x:
            val = val35 * (7**m)
            result.add(val)
            m += 1
        l += 1
    k += 1

# Сортируем и выводим
for num in sorted(result):
    print(num, end=' ')
print()
