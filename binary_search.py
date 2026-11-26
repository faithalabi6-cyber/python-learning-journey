#farthest left 

def binary_search(nums:list[int] , target: int) ->int:
    if len(nums) == 0:
        return (-1,0)


    low = 0
    high  = len(nums) -1

   # lis = []

    while low <= high:
        for i in range(len(nums)):
            #if 
           # if nums[low] is None and target is not None:

              #  return(f"")


            if nums[low] == target:
                return(f"({i},comparisons)")
            elif nums[low] == target :
            
                return(f"(-1,comparisons)")
print(binary_search([1, 3, 3, 3, 5, 8], target = 3))
print(binary_search([1, 3, 5, 8],target = 4 ))
print(binary_search([],                 target = 7 ))



