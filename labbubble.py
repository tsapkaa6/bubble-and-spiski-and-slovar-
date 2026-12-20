import random
import time
def main():
    random.seed(42)
    BASE = [random.randint(0, 9999) for _ in range(5000)]
    DATA = {
        "A_random": BASE,
        "B_sorted": sorted(BASE),
        "C_reverse": sorted(BASE, reverse=True),
        "D_nearly": None,
        "E_dups": [random.randint(0, 49) for _ in range(5000)]}
    #создаем почти отсортированный массив
    D = sorted(BASE)
    for _ in range(50):
        i = random.randint(0, len(D) - 2)
        D[i], D[i + 1] = D[i + 1], D[i]

    DATA["D_nearly"] = D
for name, array in DATA.items():
    print(name, ":", len(array))

#2 базовая сортировка

def bubble_sort(a):
    a = a.copy()
    n = len(a)

    cmp_count = 0
    swap_count = 0
    for i in range(n - 1):
        for j in range(n - 1 - i):
            cmp_count += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count += 1
    return a, cmp_count, swap_count

#ранний выход (3)

def bubble_sort_early(a):
    a = a.copy()
    n = len(a)

    cmp_count = 0
    swap_count = 0
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            cmp_count += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count += 1
                swapped = True
        if not swapped:
            break
    return a, cmp_count, swap_count

#ГОВНО (ГРАНИЦЫ)

def bubble_sort_boundary(a):
    a = a.copy()
    n = len(a)
    cmp_count = 0
    swap_count = 0
    boundary = n - 1
    while boundary > 0:
        last_swap = 0
        for j in range(boundary):
            cmp_count += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count += 1
                last_swap = j
        boundary = last_swap
    return a, cmp_count, swap_count

#ТЕСТЫ

for name, array in DATA.items():
    start_time = time.perf_counter()
    result, comparisons, swaps = bubble_sort(array)
    elapsed_time = time.perf_counter() - start_time
    correct = result == sorted(array)
    print("\nНабор:", name)
    print("Сортировка правильная:", correct)
    print("Количество сравнений:", comparisons)
    print("Количество обменов:", swaps)
    print("Время:", elapsed_time, "секунд")

#ТЕСТ 2

print("\n=== СОРТИРОВКА С РАННИМ ВЫХОДОМ ===")

for name, array in DATA.items():
    start_time = time.perf_counter()
    result, comparisons, swaps = bubble_sort_early(array)
    elapsed_time = time.perf_counter() - start_time
    print("\nНабор:", name)
    print("Сортировка правильная:", result == sorted(array))
    print("Количество сравнений:", comparisons)
    print("Количество обменов:", swaps)
    print("Время:", elapsed_time, "секунд")


#TECT 3

print("\n=== СОРТИРОВКА С ГРАНИЦЕЙ ПОСЛЕДНЕГО ОБМЕНА ===")

for name, array in DATA.items():
    start_time = time.perf_counter()
    result, comparisons, swaps = bubble_sort_boundary(array)
    elapsed_time = time.perf_counter() - start_time
    print("\nНабор:", name)
    print("Сортировка правильная:", result == sorted(array))
    print("Количество сравнений:", comparisons)
    print("Количество обменов:", swaps)
    print("Время:", elapsed_time, "секунд")

