

def run_length(char):
    # character = input("Enter character: ").islower()
    result = []
    seen = {}
    for elem in char :
        if elem in seen :
            seen[elem] += 1
        else :
            seen[elem] = 1

    for k, v in seen.items() :
        result.append(k)
        result.append(str(v))

    return "".join(result)

# print(run_length("aaabbc"))


def run_length(char):

    result = ""
    sample = []

    text = char.strip()

    for ch in text:
        sample.append(ch)


    res = []
    for item in sample:

        if len(res) == 0:
            res.append(item)
            res.append(1)
            print(res)
        elif item == res[-2]:
            res[-1] += 1

        elif item != res:
            res.append(item)
            res.append(1)

    for item in res :
        if type(item) == str:
            result += item
        else :
            result += str(item)

    return result
    

print(run_length("aaabbc"))

            




