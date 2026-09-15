n = int(input("Enter nmber of terms:"))
a = 0
b = 1
i = 0
while i<n:
    print(a,end=" ")
    c = a + b
    a = b
    b = c
    i += 1
