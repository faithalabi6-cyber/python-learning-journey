#two matrixes a and b product which is multiplication
m = [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15], [16, 17, 18, 19, 20]]
def transpose(m):
    for i in range(len(m)):
        for j in range(len(m[i])):
           # print(m[i][j])




            m[i][j], m[j][i] = m[j][i], m[i][j]
    return m
print(transpose(m = m))


