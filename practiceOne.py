import requests

"""string"""

s1 = "hello"

s2 = s1[::-1]

print(s2)

s3 = ''

for int in range(len(s1) - 1, -1, -1):
    s3 = s3 + s1[int]

print('s3:' + s3)

list1 = [1, 2, 3, 4, 5, 6, 6, 6]

list2 = []

dic = {"user": "a", "pwd": "123"}
dic1 = {}

for dig in list1:
    if dig not in dic1:
        dic1[dig] = 1
    else:
        dic1[dig] = dic1[dig] + 1

for items in dic1.items():
    print(items)

list_one = [1, 23, 56]
list_two = [56, 58]
list_three = []


def jiao_ji(list1, list2):
    for int in list1:
        for jnt in list2:
            if int == jnt:
                list_three.append(int)
    print(list_three)
    return list_three


jiao_ji(list_one, list_two)
# 注释
s_one = "abc"
list_ten = [1, 2, 3]

list_ten.reverse()
for i in list_ten: print(i)
dic_ten = {'user': 'a', 'pwd': '1'}
for item in dic_ten.keys(): print(item, dic_ten[item])


class addTest:
    def __init__(self, a, b):
        return None

    def add(self, a, b):
        return a + b


add_one = addTest(1,2)
t=add_one.add(1, 2)
print(t)
