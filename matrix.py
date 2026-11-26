#matrix = [[2, 4, 6], [1, 3, 5], [10, 20, 30]]

#row = 0

#for i in range(len(matrix)):
#for i, row in enumerate(matrix, start= 1):
       #3 total_row = 0
       # for i in range(len(row)):
                
       # for num in row:
               # total_row += num
        #average = total_row / len(row)
#for j , column in enumerate(matrix, start =1):
    # total_column = 0
    # for num in column:
              #  total_column += num
#(f"Row {i} total :{total_row}")
#print(f"Column {i} total :{total_column}")
#print(f"Average: {average}")




matrix = [
    [1, 4, 7],
    [2, 3, 4],
    [10, 20, 30]
]

for index, row in enumerate(matrix, 1):
    row_total = sum(row)
    avg = row_total / len(row)
    print(f"Row {index} total: {row_total} | Row {index} average: {avg:.1f}")

num_columns = len(matrix[0])
for col_index in range(num_columns):
    col_total = sum(row[col_index] for row in matrix)
    print(f"Column {col_index + 1} total: {col_total}")
