#  Write a function to return the product of numbers from 1 to n using a while loop


def productFun(x):
    mult=1
    while(x>=1):
        mult = mult*x
        x = x-1
    return mult

a = int(input("Enter the number:"))

retVal = productFun(a)
print(retVal)
