#1
text = " Привет, Python! "
clean_text = text.strip()
print("1 Задание")
print(clean_text)
print(clean_text.upper())
print(clean_text.lower())

#2
prog = "программа"
print("2 задание")
print(prog[0])
print(prog[-1])
print(prog[:3])
print(prog[::-1])

#3
print("3 ЗАДАНИЕ")
name = "Иванов Иван Иванович"
parts = name.split()
for part in parts:
    print(part)

print(" | ".join(parts))

#4
print("4 ЗАДАНИЕ")
frukt = {"яблоко": 80, "груша": 120}
frukt["слива"] = 150
frukt["яблоко"] = 90
del frukt["груша"]

print(frukt)
print(len(frukt))

#5
print("5 ЗАДАНИЕ")
student = {"name": "Аня", "group": "ИВТ-21"}
print(student["name"])
print(student.get("age", "не указан"))
print("group" in student)

#6
print("6 задание")
scores = {"Аня": 85, "Борис": 54, "Вера": 91}
for name, score in scores.items():
    if score >= 60:
        print(f"{name} — {score}")

#7
print("7 задание")
cities = "москва казань москва"
city_counts = {}
for city in cities.split():
    city_counts[city] = city_counts.get(city, 0) + 1
for city, count in city_counts.items():
    print(city, count)