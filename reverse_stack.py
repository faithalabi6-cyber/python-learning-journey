def insert_bottom(stack, item):
    if len(stack) == 0:
        stack.append(item)
        return 
    top = stack.pop()
    insert_bottom(stack,item)
    stack.append(top)


def reverse_stack(stack):
    if len(stack) == 0:
        return
    top = stack.pop()
    reverse_stack(stack)
    insert_bottom(stack,top)
stack = [1, 2, 3, 4, 5]
reverse_stack(stack)
 
print(stack)