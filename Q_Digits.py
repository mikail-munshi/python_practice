n = int(input())
for i in range(n):
    num = int(input())
    if num==0:
        print(0)
        continue
    while(num>0):
        print(num%10, end=" ")
        num = int(num/10) # num//=10
    print()
