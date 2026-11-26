text = "banana"
count = 0
#tx = "a"
for i in text:
   if i == "a":
        count += 1
#print(count)





text ="experience"

count = 0

for i in text:
    if  i == "e":
        count += 1
#print(count)


text = "programming"
count = 0
for i in text:
    if i == "m":
        count +=1
#print(count)




text = "banana"
count = 0
for ch in text:
        if not ch == "a":
             
   # if ch != "a":
         count += 1
print(count)


text = "mississippi"
count = 0
#current_character = ""
for ch in text:
    if ch == "s":
        count += 1
print(count)


text = "programming"
count = 0

for ch in text:
    if not ch == "m":
        count += 1
print(count)


text = input("Enter text: ")
count = 0
for ch in text:
    if ch != "a":
        count += 1
print(count)



text = input("Enter text: ")
vowels = "aeiou"
count = 0


for ch in text:
    if ch in vowels:
        count +=1
print(count)