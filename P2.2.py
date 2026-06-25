# a
t = ("krish", "ashish", "romit", "om", "raj")
print("Tuple:", t)

# b
print("First Element:", t[0])
print("Last Element:", t[-1])

# c
print("Middle 3 Elements:", t[1:4])

# d
t2 = ("sam", "rohan")
print("Concatenated Tuple:", t + t2)

# e
print("Reversed Tuple:", t[::-1])

# f
t3 = ("krish", "ashish", "krish", "om")
print("Count of krish:", t3.count("krish"))

# g
print("Index of romit:", t.index("romit"))

# h
if "ashish" in t:
    print("ashish exists in tuple")
else:
    print("ashish not found")

# i
lst = ["a", "b", "c"]
tuple_from_list = tuple(lst)
print("Tuple from List:", tuple_from_list)

# j
num = (5, 2, 8, 1, 3)
print("Sorted Tuple:", tuple(sorted(num)))

# k
print("Repeated Tuple:", ("krish", "ashish") * 3)

# l
try:
    t[0] = "newname"
except TypeError as e:
    print("Tuple is immutable:", e)
