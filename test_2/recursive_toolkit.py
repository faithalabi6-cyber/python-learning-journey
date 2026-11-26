def digit_sum(n):
    if n == 0:
        return 0
    if n < 10:
        return n
    #digit = n %10
    #num = n // 10

   # total_sum = digit + digit_sum(1234)
    return (n % 10) + digit_sum(n//10)
print(digit_sum(1234))





def reverse_text(text):


   # text = ""
    if len(text) <=1:

        return text
    last = text[-1]
    first = text[:-1]
    return last + reverse_text(first)
print(reverse_text("abc") )
   # if text = text[0]:


def count_char(text, ch):
    if not text:
        return 0
    if ch == text[0]:
        return 1 + count_char(text[1:], ch)
    else:
        return count_char(text[1:], ch)
print(count_char("banana", "a") )




#so i placed exp before base at first it was running 0 ,i need to know why
def power(base, exp):
    if exp == 0:
        return 1
   # power(base, exp) = power(base, exp -1)
    return base * power(base, exp -1)
print(power(2, 10))                   # 1024
print(power(5, 0))  




