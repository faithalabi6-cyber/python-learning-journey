#def binary_num(n):

    #divide num by 2
    #if n == 0:
       
        #keep track of the rm
       #return "0"

       # take the whole num and divide by 2 again
     #rem = []
    #while n > 0:
       # if n % 2 == 0:
           # rem.append(str(rem))


           #3 n = n // 2
    #return "".join(rem[::-1])
#print(binary_num(25))

    #if n // 2 == 0:

def binary(n):
    if n == 0:
        return "0"
        
    remainders = []
    while n > 0:
        remainder = n % 2      
        remainders.append(str(remainder))
        n = n // 2             
        
    return "".join(remainders[::-1])

print(binary(10))  
print(binary(25))

