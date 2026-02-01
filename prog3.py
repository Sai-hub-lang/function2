# write a function to return the cube of a number


def cubeFun(x):
    c = x*x*x
    return c
a = int(input("Enter the number:"))
retval = cubeFun(a)
print(retval)
