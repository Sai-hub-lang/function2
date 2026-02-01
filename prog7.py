# Write a function to return the factorial of a number using a while loop 



def factFun(num):
    fact = 1
    if num == 0:
        return 1
    while(num>0):
        fact = fact * num

        num = num - 1 
    return fact

a = int(input("Enter the number:"))
retVal = factFun(a)
print(retVal)
