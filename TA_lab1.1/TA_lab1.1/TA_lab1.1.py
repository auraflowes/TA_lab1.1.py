import math

r = float(input("Введіть радіус R: "))

if r < 0:
    print("Радіус не може бути від'ємним і не дорівнює 0")
    exit()

# L = 2 * pi * r
length = 2 * math.pi * r
# S = pi * r^2
area = math.pi * pow(r, 2)

# Виводимо результат
print("Довжина кола:", round(length, 2))
print("Площа круга:", round(area, 2))
