def func(teachers:dict) -> dict:
    result = {}
    lst = []
    books = []
    name = []
    for keys in teachers.keys():
        name.append(keys)
    for values in teachers.values():
        lst.append(values.split(', '))
    for i in range(len(lst)):
        if len(lst[i]) > 1:
            res = []
            for f in lst[i]:
                res.append(my_dict[f])
            result[name[i]] = ', '.join(res)
        else:
            f = lst[i][0]
            result[name[i]] = my_dict[f]
    return result
my_dict = {"Детектив": "Шерлок Холмс", "Фантастика":"Гарри Поттер и Орден Феникса"}
teachers = {"Алексей":"Детектив, Фантастика", "Илья":"Фантастика", "Денис":"Детектив"}
print(func(teachers))