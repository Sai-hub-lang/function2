# write a function to check whether a number is a prime number or not using a while loop



def primeFun(x):
    if x<1:
         return False
     
    for i in range(2,x):
        if x%i==0:
            return False
        else:
            return True
a = int(input("Enter the number to check to number is prime or not:"))
retval = primeFun(7)

print(retval)


