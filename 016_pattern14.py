num = "ABCDEFGHIJKLMNOP"
ls = list(num)
for i in range(n+1):
    for j in range(i+1):
        print(ls[j], end =' ')
    print()
#-------------------------------

for i in range(n+1):
    for j in range(65,65+i):
        print(chr(j), end = ' ')
    print()
