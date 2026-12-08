s = "Radhika"
count = 0
i = 0

while i < len(s):
    if s[i] in "AEIOUaeiou":
        count += 1
    i += 1

print(count)
