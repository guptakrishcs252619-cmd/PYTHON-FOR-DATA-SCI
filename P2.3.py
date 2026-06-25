# a 
numbers = [10, 20, 30, 20, 40]

print("List:", numbers)
print("Largest Number:", max(numbers))

# b
unique = list(set(numbers))
print("Without Duplicates:", unique)

# c
count = 0
for num in numbers:
    if num % 2 == 0:
        count += 1
print("Even Numbers Count:", count)

# d
user_list = []
for i in range(5):
    num = int(input("Enter a number: "))
    user_list.append(num)

print("User List:", user_list)

# e
def average(lst):
    return sum(lst) / len(lst)

print("Average:", average(numbers))

# f
text = "krish"
char_list = list(text)
print("Character List:", char_list)

# g
names = ["krish", "ashish", "romit"]
joined = " ".join(names)
print("Joined String:", joined)
