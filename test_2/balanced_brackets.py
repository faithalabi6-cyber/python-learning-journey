#
#def is_balanced(text) -> bool:


   # is_balanced = False

    #opening_brac = { "[", "[",


   # }


    #lis = []



   # stack = []


def is_balanced(text):
    stack = []
    bracket_map = {
        ')':'(',
        ']' : '[',
        '}' : '{'
        }
    for char in text:
        if char in '(' '[''{':
            stack.append(char)
        elif char in bracket_map:
            if len(stack) == 0:
                return False
            if stack != []:
                top_element = stack.pop()   
            if top_element != bracket_map[char]:
                return False
    return len(stack)== 0

print(is_balanced("(a + b) * [c - d]") )  # True
print(is_balanced("{[()]}"))              # True
print(is_balanced("([)]"))                # False
print(is_balanced("(("))              # False
print(is_balanced("}{"))                  # False
print(is_balanced(""))                   # True


             


