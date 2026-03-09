name = input("Faizan:")
age  = int(input("21:"))
skill = input("office manager:")

print("Hello", name)
print("My skill is", skill)
print("next year i will be", age + 1)

if age >= 18 and skill.lower() == "python":
    print("You are ready for backend internship.")
else:
    print("Keep building skills. You are on the way.")

