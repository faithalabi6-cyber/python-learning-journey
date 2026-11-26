#def is_leap_year(year):
   # return year % 4 == 0 and (year % 100!= 0 or year % 400 == 0)
#year = int(input("Enter year:"))





#f is_leap_year:
  #  print(f"{year} is a leap year")
#else:
   # print(f"{year} is not a leap year")
#print(f"{year} is a leap year: {is_leap_year(2024)}")

# how do i call a func and also print it out in a statement



def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

year = int(input("Enter year: "))

if is_leap_year(year):
    print(f"{year} is a leap year!")
else:
    print(f"{year} is not a leap year.")
