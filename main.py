# 21
a = ["hi", "hello", "world", "python"]
print(a)

b = list(filter(lambda el: len(el) % 2 == 0, a))
print(b)

# 22
a = ["java", "python", "javascript", "c++"]
print(a)

b = list(filter(lambda el: len(el) > 5, a))
print(b)

# 23
a = ["python", "java", "kotlin", "go"]
print(a)

b = list(filter(lambda el: el[-1] == "n", a))
print(b)

# 24
a = ["abc1", "hello", "test2", "world"]
print(a)

b = list(filter(lambda el: el.isalnum(), a))
print(b)

# 25
a = ["abc1", "hello", "test2", "world"]
print(a)

b = list(filter(lambda el: el.isalpha(), a))
print(b)

# 26
a = [None, 1, 2, None, 3, 4]
print(a)

b = list(filter(lambda el: el != None, a))
print(b)

# 27
a = [True, False, True, False]
print(a)

b = list(filter(lambda el: el == True, a))
print(b)

# 28
a = [0, 1, False, 2, "", 3]
print(a)

b = list(filter(lambda el: el, a))
print(b)

# 29
a = [1, 2.5, 3, "4", 5]
print(a)

b = list(filter(lambda el:  isinstance(el, int), a))
print(b)

# 30
a = [1, 2.5, 3.0, "4", 5]
print(a)

b = list(filter(lambda el: isinstance(el, float), a))
print(b)
