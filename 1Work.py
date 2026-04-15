#списоктогу основной функциялар
#len - количество элементов
city=["Bishkek","Karakol","Osh","Talas"]
print(len(city))

#max
numbers=[1,2,3,4,5]
print(max(numbers))
print(min(numbers))

#sorted-сортировка
#reverse=True-чонунан кичинесине карай
print(sorted(numbers,reverse=True))

#sum
print(sum(numbers))
print(len(numbers))
print(sum(numbers)/len(numbers))

#списоктогу негизги операторлор
# +-эки списокту кошуп берет
# *-кайталап берет
# in-ичинде (true-folse)
# del-удаление (индекс аркылуу)
lst_1=[1,3,5]
lst_2=[2,4,6]
lst_3=lst_1+lst_2
print(sorted(lst_3))
print(lst_1*4)#in-ичинде

numbers=[1,2,4,68,87,44]
print(2 in numbers)

#del
print(numbers)
del numbers[1]
print(numbers)

#основные методы списков
#append-аягына элемент кошот
names=["Sezim","Aika","Rayana"]
names.append("Ardak")
print(names)
#insert-белгилуу бир индекске элемент койот
names=["Sezim","Aika","Rayana"]
names.insert(1, "Ariet")
print(names)
#remove - берилген элементти очурот
names.remove("Sezim")
print(names)
#pop - индекс аркылуу очурот жана кайра кайтарып берет
names=["Sezim","Aika","Rayana"]
a=names.pop(1)
print(a)
print(names)

#clear - тазало
names=["Sezim","Aika","Rayana"]
names.clear()
print(names)

#index - элементтин индексин табат
nums=[1,3,54,4,5,6,56,8,34,10]
print(nums.index(34))

#count - элемент канча жолу бар экенин текшерет
nums = [1,2,3,4,5,1]
print(nums.count(1))

#sort
nums = [1,6,2,5,3,4]
nums.sort()
print(nums)

#revers
nums=[3,56,4,7,6,8,9]
nums.sort(reverse=True)
print(nums)

#copy - списоктун копиясы
a = [1,2,3,4,5,6]
a.append(25)
b=a.copy()
b.append(5)
a.append(67)

print(a)
print(b)
