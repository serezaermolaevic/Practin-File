def convertation_rims_number(r) -> str:
    lst = list(map(str,input().strip().upper()))
    lst.append('G')
    t = 0
    for i in range(len(r)):
        if i+1 < len(lst) and number_dict[lst[i]] < number_dict[lst[i+1]]:
            t -= number_dict[lst[i]]
        else:
            t += number_dict[lst[i]]
    return t
s = str(input())
number_dict = {"I":1, "V":5, "X":10, "L":50, "C":100, "D":500, "M":1000 , 'G':0}
print(convertation_rims_number(s))