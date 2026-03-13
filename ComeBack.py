#1

print("mugiwara luffy")
print(7)
print(10 + 30)


#2


a = 15
b = 4

print("jami:", a + b)
print("sxvaoba:", a - b)
print("namravli:", a * b)
print("ganayofi:", a / b)

print("mteli ricxvebi:", a // b)
print("nashti:", a % b)

print("a da b xarisxShi:", a ** b)




num1 = float(input("sheiyvanet pirveli ricxvi: "))
num2 = float(input("sheiyvanet meore ricxvi: "))

print("jami:", num1 + num2)
print("sxvaoba:", num1 - num2)
print("namravli:", num1 * num2)
print("ganayofi:", num1 / num2)

#3

num = float(input("sheiyvanet ricxvi: "))

if num > 0:
    print("rixcvi dadebitia")
elif num < 0:
    print("uaryofitiaა")
else:
    print("rixcvi 0-ia")



temp = float(input("sheiyvanet temperatura: "))

if temp > 30:
    print("zalian cxela")
elif temp >= 20:
    print("tbila")
elif temp >= 10:
    print("GRILA")
else:
    print("CIVA")


num = int(input("sheiyvanet ricxvi: "))

if num % 2 == 0:
    print("ricxvi luwia")
else:
    print("ricxvi kentia")


age = int(input("sheiyvanet asaki: "))

if age < 5:
    print("BILETEBI UFASOA")
elif age <= 12:
    print("biletis fasi =5 lari")
elif age <= 17:
    print("biletis fasi 8 lari")
elif age >= 65:
    print("biletis fasi 6 lari")
else:
    print("biletis fasi 12 lari")

#4

total = 0

while True:
    price = float(input("sheiyvanet produktis fasi (0 - gassvlelada): "))

    if price == 0:
        break
    elif price < 0:
        print("shetanet fasi 0-ze meti")
    else:
        total += price

print("saerto:", total)

if total > 100:
    discount = total * 0.10
    new_total = total - discount
    print("tqven miget 10% fasdakleba!")
    print("axali jami:", new_total)



count = 0

for i in range(1, 1001):
    if i % 10 == 0:
        print(i)
        count += 1

print("10-is jeradi ricxvebi:", count)


#5

total = 0

while True:
    num = float(input("sheiyvanet ricxvi: "))

    if num == 0:
        break

    if num > 0:
        total += num

print("dadebiti ricxvebis jami:", total)



num = input("sheiyvanet ricxvi: ")

print("tsifrebis raodenoba:", len(num))





n = int(input("sheiyvanet ricxvi: "))

even = 0
odd = 0

for i in range(1, n + 1):
    if i % 2 == 0:
        even += 1
    else:
        odd += 1

print("luwi ricxvebis raodenoba:", even)
print("kenti ricxvebis raodenoba:", odd)





#6

n = int(input("sheiyvanet ricxvi: "))

for i in range(1, 11):
    print(n, "x", i, "=", n * i)




for i in range(1, 51):

    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")

    elif i % 3 == 0:
        print("Fizz")

    elif i % 5 == 0:
        print("Buzz")

    else:
        print(i)



n = int(input("sheiyvanet ricxvi: "))

for i in range(n, 0, -1):
    print("*" * i)


#7

for i in range(1, 11):
    for j in range(1, 11):
        result = i * j
        if result % 2 == 0:
            print(result, end="\t")
    print()



for i in range(1, 6):
    for j in range(5):
        print(i + j, end=" ")
    print()



students = ["Giorgi", "Ana", "Nikoloz"]
languages = ["Python", "JavaScript", "Java"]

for student in students:
    for language in languages:
        print(student, "-", language)



for i in range(8):
    for j in range(8):
        if (i + j) % 2 == 0:
            print("#", end=" ")
        else:
            print("-", end=" ")
    print()


#8


fruits = ["vashvli", "banani", "atami", "portoxali", "yurdzeni"]

print("pirveli xili:", fruits[0])
print("bolo xili:", fruits[-1])
print("bolo dan mesame:", fruits[-3])
print("meoredan bolumde:", fruits[1:])



colors = ["witeli", "lurji", "mwvane", "yviteli", "stafilosferi"]

colors[0] = "tetri"
colors[2] = "vardisferi"
colors[-1] = "shavi"

print(colors)




#9

my_list = [10, "apple", 25, "banana", 40, "orange", 55, "kiwi", 70, "grape"]

my_list[0] = "pirveli"
my_list[-1] = "bolo"

print("Shecvlili sia:", my_list)




items = [1, 2, 3, 4]

items.append(5)
items.append(6)
items.append(7)

items.insert(2, "axali elementi")

print("saboloo sia:", items)




numbers = [5, 10, 15, 20, 25, 30, 35, 40]

numbers.remove(20) 
numbers.pop(3)       

print("shemdegi:", numbers)