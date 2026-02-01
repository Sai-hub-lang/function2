# write a function to return the average of the marks of 5 subjects using a while loop



def avgFun(x):
    avg = 0
    while(x>0):
        a = int(input("Enter the Marks of subject :"))
        avg = avg + a
        x=x-1
    return avg

c = int(input("Enter the total subject to find the average marks:"))

retVal = avgFun(c)

print(retVal//c)

    
