'''jewels="Aa"
stones="aAAbbbb"
count=0
for i in stones:
    if i in jewels:
        count+=1
print(count)'''


'''list=[1,4,6,3,2,3,1,3,4,3]
value=3
for i in list:
    if i ==value:
        list.remove(i)
print(list)
print(len(list))'''


'''list=[1,4,6,3,2,3,1,3,4,3]
value=3
count=0
for i in list:
    if i !=value:
        count+=1
print(count)'''


'''n = 49
total = 0

while n > 0:
    total += n % 10
    n //= 10

while total >= 10:
    total = total // 10 + total % 10

print(total)'''


'''lst = [0, 1, 0, 3, 0, 12]

for i in lst:
    if i != 0:
        print(i, end=" ")

zeros = lst.count(0)

for i in range(zeros):
    print(0, end=" ")'''

lst = [0, 1, 0, 3, 0, 12]

for i in lst:
    if i == 0:
        lst.remove(i)
        lst.append(0)

print(lst)
