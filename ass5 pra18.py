print("Leap years between 2021 and 2026:")
count=0
for i in range(2021,2027):
    if i % 4 == 0:
        print(i)
        count=count+1
        print("total leap years:",count)
