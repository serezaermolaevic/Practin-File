import re
def count_words():
    lst = []
    counted = []
    result = []
    r = 0
    with open('text.txt', 'r',encoding='utf-8') as file:
        content = file.read()
        new_content = re.sub(r'[^\w\s]', ' ', content)
    with open('text.txt', 'w', encoding='utf-8') as file:
        file.write(new_content)
    with open('text.txt', 'r',encoding='utf-8') as file:
        text = file.read()
        words = text.lower().split()
    result.append(len(words))
    for i in words:
        if i.lower() not in lst:
            r += 1
            lst.append(i)
    result.append(r)
    with open('text.txt', 'r', encoding='utf-8') as file:
        text = file.read()
        for j in words:
            counted.append(text.lower().count(j.lower()))
    result.append(lst[counted.index(max(counted))])
    for i in result:
        print(i)
print(count_words())