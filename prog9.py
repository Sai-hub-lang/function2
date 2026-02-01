# Write a function to check whether a number is a composite number or not using a while loop

def compositeFun(num):

    if num<=1:
        return True

    for i in range(1,num):
        if num%i==0:
            return True
        else:
            return False
n = int(input("Enter the number to check composite or not:"))
retVal = compositeFun(n)

print(retVal)
