n = int(input())

inp = input()
even =0
odd = 0
neg =0
pos = 0

numbers = inp.split()
for i in range(0,n):
    num = int(numbers[i])
    if(num>0):
        pos+=1
    elif(num<0):
        neg+=1

    if(num%2 ==0):
        even+=1
    else:
        odd+=1

print("Even:",even)
print("Odd:",odd)
print("Positive:",pos)
print("Negative:",neg)

