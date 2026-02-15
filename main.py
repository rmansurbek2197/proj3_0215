# 1
matn = input()
count = 0
for harf in matn:
    if harf.isdigit():
        count += 1
print(count)

# 2
matn = input()
count = 0
for harf in matn:
    if harf.isalpha():
        count += 1
print(count)

# 3
matn = input()
count = 0
for harf in matn:
    if harf == " ":
        count += 1
print(count)

# 4
matn = input()
new = ""
for harf in matn:
    if harf != "a":
        new += harf
print(new)

# 5
matn = input()
print(matn.replace(" ", "_"))
