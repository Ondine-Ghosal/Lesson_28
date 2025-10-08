def BS(a):
    n = len(a)
    for i in range(n):
        swap = False
        for j in range(0, n-i-1):
            if a[j] > a[j+1] : 
                a[j], a[j+1] = a[j+1], a[j]
                swap = True
        if swap == False:
            break
a = [64, 34, 25, 12, 22, 11, 90]
BS(a)
print("Sorted array: ")
for i in range(len(a)):
    print("%d" %a[i], end=" ")