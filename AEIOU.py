x = int(input())


for i in range(x):
    line = input()
    count = 0
    for char in line:
        if char in 'aeiou':
            count += 1
    print(count)