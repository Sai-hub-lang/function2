# Write a function to return the maximum number among 3 numbers.


def maxNum(x,y,z):
    if x>y and x>z:
        return x
    elif y>x and y>z:
        return y
    else:
        return z
a = int(input("Enter the 1st number:"))
b = int(input("Enter the 2nd number:"))
c = int(input("Enter the 3rd number:"))
retval = maxNum(a,b,c)
print(retval)
