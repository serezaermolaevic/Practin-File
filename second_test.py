def extreme_values(data: str, number_of_neighboors: int) -> str:
    lst = list(map(float,data.split(' ')))
    minimum = []
    maximum = []
    for i in range(number_of_neighboors,len(lst)-number_of_neighboors):
        if lst[i-1] > 0 and lst[i] < 0 and lst[i+1] > 0:
            minimum.append(lst[i])
        elif lst[i-1] < 0 and lst[i] > 0 and lst[i+1] < 0:
            maximum.append(lst[i])
    if len(minimum) == 0 and len(maximum) == 0:
        return 'Экстерумов нету'
    else:
        return min(minimum), max(maximum)
print(extreme_values('1.4 -1.2 2.0 -3.2 4.0 -5.6', 2))