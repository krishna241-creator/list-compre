num = int(input("Enter a number: "))

odd = []
even = []

for i in range(1, num):
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Odd numbers:", odd)
print("Even numbers:", even)

fruits = ["apple", "banana", "mango", "grapes", "orange"]
new_list = []

for fruit in fruits:
    new_list.append(fruit.capitalize())

print("Original list:", fruits)
print("Updated list:", new_list)