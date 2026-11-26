def hanoi(n, sources,target, helper):
    if n == 0:
        return []
    
    step_1 = hanoi(n -1, sources,helper, target)


    step_2 = [(sources, target)]

    step_3 = hanoi(n-1,helper, target, sources)
   # res  += step_1

    return step_1 + step_2 + step_3

for disks in range(1,10):
   
   master_list =  hanoi(disks, "A", "C","B")
   total_moves = (len(master_list))
print(f"Disks: {disks:<2} | Total Moves: {total_moves:<4}")
print(hanoi(1, "A", "C", "B"))
print(hanoi(5, "A", "C", "B"))


