#numbers = [1, 2, 3, 2, 4, 5, 1] 


#seen = 0
#for n in range(len(numbers)):
  # if numbers[n] not in seen:
     # seen += numbers[n]
      #print(seen)



numbers = [1, 2, 3, 2, 4, 5, 1]
seen = []

dup = []
for num in numbers:
    if num in seen:
        if num not in dup:
            #dup += num
           dup.append(num)
    else:
        seen.append(num)
print(dup)





