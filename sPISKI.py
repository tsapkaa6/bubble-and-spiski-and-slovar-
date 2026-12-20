#1
producti = ["хлеб", "молоко", "яйца"]
producti.append("сыр")
producti.insert(0, "вода")
producti.remove("молоко")
print(producti)
print("Длина:", len(producti))

#2
print("ЗАДАНИЕ 2")
ocenki = [5,4,3,5,5,4,2]
k = 0
for i in ocenki:
    k += i
avg = k / len(ocenki)
print("сумма:", k)
print("средний балл:", avg)

#3
print("ЗАДАНИЕ 3")
nums = [17, -4, 32, 8, 32, 0, 15]
max = nums[0]
index = 0
for i in range(1, len(nums)):
    if nums[i] > max:
        max = nums[i]
        index = i
print("макс число ", max)
print("индекс числа ", index)

#4
print("ЗАДАНИЕ 4")
digits = [3, 8, 15, 22, 7, 10, 0, 41]
chet = []
for i in digits:
    if i % 2 ==0:
        chet.append(i)
print("четкие: ",chet)
print("количество четких чисел: ", len(chet))

#5.1
print("ЗАДАНИЕ 5.1")
spsk = [1, 2, 3, 4]
newspsk = [spsk[-1]]
for i in range(len(spsk) -1):
    newspsk.append(spsk[i])
print("новый список:", newspsk)


#5.2
print("ЗАДАНИЕ 5.2")
spisok = [1, 2, 3, 4]
last = spisok[-1]
spisok.remove(last)
spisok.insert(0, last)
print(spisok)

#6
print("ЗАДАНИЕ 6")
def sort(lst):
    flgsort = True
    for i in range(len(lst) - 1):
        if lst[i] > lst[i + 1]:
            flgsort = False
            break
    if flgsort:
        print("отсортирован")
    else:
        print("неотсортирован")

for test in ([1, 3, 3, 7, 9], [2, 5, 4, 8], [6]):
    print(test)
    sort(test)

