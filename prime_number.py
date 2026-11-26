#prime number

#can be divisible by 1 and itself 


def is_prime(n):
    if n <= 1:
        return False

    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True



print(is_prime(11))




def prime_sum(num):
    prime =[]
    number = 2
    while number <= num:
        is_prime = True
        i = 2


    while i * i = 
