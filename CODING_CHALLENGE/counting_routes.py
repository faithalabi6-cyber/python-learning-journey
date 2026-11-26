def count_paths(rows, cols):
    if rows < 1 or cols < 1:
        return 0
    elif rows == 1 or cols == 1:
        return 1
    else:
        return count_paths(rows -1,cols) + count_paths(rows,cols - 1)
print(count_paths(2,2))
print(count_paths(3, 3))
print(count_paths(3, 2))
print( count_paths(1, 5))
print(count_paths(3, 7))
