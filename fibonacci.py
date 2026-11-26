#print the first N numbers of the sequence


#calculate the sum of only the even numbers

#print in reverse order without using :-1




#for i in range(1, n +1):
   # print(sequence)


    #for i in sequence:
  #  a, b = 1,2
   # even_sum = 0
       # if i % 2 != 0:
   # while a < n:
      #  even_sum += a
       # a, b = b, a + b
        #print(even_sum)
       # break


            
            #how do i add the total of the even numbers


# def sum_even_fibonacci(n):
#     a, b = 1, 1
#     even_sum = 0
    
#     while b <= n:
#         if b % 2 == 0:
#             even_sum += b
#         a, b = b, a + b
        
#     return even_sum


# n = 8
# print (sum_even_fibonacci(n))




# def fibonacci_even_sum(n_no):
#     if n_no <= 0:
#         print("Please enter a positive integer.")
#         return

#     a, b = 0, 1
#     even_sum = 0
    
#     print(f"Fibonacci sequence ({n_no} terms):")
    
#     for _ in range(n_no):
#         print(a, end=" ")
        
#         if a % 2 == 0:
#             even_sum += a
            
#         a, b = b, a + b

    
        
#     print
# n = 8
# fibonacci_even_sum(n)




def reverse_fibonacci_even_sum(n_no):
    if n_no <= 0:
        print("Please enter a positive integer.")
        return

    fib_list = []
    a, b = 0, 1
    even_sum = 0
    
    for _ in range(n_no):
        fib_list.append(a)  
        
        if a % 2 == 0:
            even_sum += a   
            
        a, b = b, a + b    

    print(fib_list)
    print(f"Reversed: ({n_no})")
    for i in range(len(fib_list) - 1, -1, -1):
        print(fib_list[i], end=" ")
    print()
    print(f"Even sum: {even_sum}")

n= 8
reverse_fibonacci_even_sum(n)




