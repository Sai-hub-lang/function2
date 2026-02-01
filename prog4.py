# Write a function to return the sum of numbers between ranges using a while loop


def sumFun(x):
    sum = 0
    for i in range(x+1):
        sum = sum+i
    return sum
num = int(input("Enter the number:"))

retVal = sumFun(num)
print(retVal)



