# Write a function to check whether a number is a perfect number or not using a while loop


def perfectFun(num):
    perfect=0
    for i in range(1,num):
        if num%i==0:
            perfect = perfect + i
    if perfect == num:
        return "Perfect"
    else:
        return "Not Perfect"
a = int(input("Enter the number to check perfect or not:"))
retVal = perfectFun(a)
print(retVal)

