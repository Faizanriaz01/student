for i in range (1, 6):
    print(f"Day {i} - Python practice done") 

x = 1
while x <=5:
    print(x)
    x += 1

for t in range(1, 4):
    for y in range(1, 4):
        print(t, y)

for f in range(10):
    if f ==5:
        break
    print(f)


for n in range(5):
    if n==2:
        continue
    print(n)

def greet(name):
    print("Hello", name)
greet("Faizan")


def add(a, b):
    return a + b
result = add(25, 25)
print(result)


def print_numbers(b):
    for b in range(b):
        print(b)
print_numbers(10)


def square_number(num):
    return num * num

def show_square(m):
    result = square_number(m)
    print("Square is:", result)
show_square(2)



def square_(num):
    return num * num

def show_square(m):
    result = square_number(m)
    print("Square is:", result)
show_square(2)

while True:
    num = int(input("7"))

    if num > 0:
        print("Valid number:", num)
        break
    else:
        print("Invalid! try again.")





sum = a +b 