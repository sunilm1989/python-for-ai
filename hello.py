user_name = "Sunil"

print(user_name)

user_name = "Apeksha"

result = 10//3

print(result)

million = 1_000_000

print(million)

first_name = "sunil"
last_name = "suryavamshi"

full_name = first_name + last_name

print(len(full_name ))

message = f"I am {million} year old"
print(message)

age = 16

can_vote = age >= 18

print(can_vote)

print(age == 16)
print(age == 20)

age = 18

if age >= 18:
    print("You can vote!")
else:
    print("You can't vote")

score = 60

if score >= 90:
    print("A - Excellent!")
elif score >= 80:
    print("B - Good job!")
elif score >= 70:
    print("C - Keep it up!")
else:
    print("F - Need improvement")

for i in range(5):
    print("Hello! - " + str(i))

for i in range(3, 6):
    print(i)

for i in range(0, 20, 2):
    print(i)

name = "Python"
for letter in name:
    print(letter)


my_list = ["A", "B", "C"]
my_mixed_list = ["A",1, 2 , "C2"]

my_mixed_list[0:3]
my_mixed_list[:-1]

numbers = [3, 1, 4, 1, 5, 9]

numbers.insert(1, 10)

numbers.reverse()

numbers.sort()

new_list = numbers.copy()

new_list.pop(-2)

new_list

numbers

def greet():
    print(f"hello numbers are {numbers}")


greet()

def check_weather(temp):
    temperature = temp
    if temperature > 30:
        print("Bad temperature")
    else:
        print("Nice temperature")

check_weather(35)

counter = 0  # Global variable

def increment():
    global counter  # Declare we want to modify the global variable
    counter += 1

counter = 0 
increment()
increment()
print(counter)  # 2

# Bad - using global variable
total = 0

def add_to_total(amount):
    global total
    total += amount

# Good - using parameters and return
def add_amounts(current_total, amount):
    return current_total + amount


total = add_amounts(total, 10)
total = add_amounts(total, 20)
print(total)  # 30

total = add_to_total(20)
print(total)

def introduce(name , age=90):
    print(f"My name is {name}")
    print(f"I am {age} years old")

introduce("sunil",35)
introduce("Sunil",100)