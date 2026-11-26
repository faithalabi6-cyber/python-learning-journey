#sentence = input("Enter sentence: ")


#res = ""


#for char in sentence:
    #if char.isalpha():
       # start = ord("A") if char.isupper() else ord("a")
       # result += chr


#if "A" <= "Z" or "a" <= "z":





def remove_spaces_capitalize(s):
    res = []
    for char in s:
        if ord(char) == 32:
            continue
        if 97 <= ord(char) or 122 <= ord(char):
            upper_char = chr(ord(char)-32)
            res.append(upper_char)
        else:
            res.append(char)
    return "".join(res)
print(remove_spaces_capitalize("hello world from python"))



    #get the ord of A subract it by 32 to give the value  a

