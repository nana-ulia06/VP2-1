dictionary = {"avchinnik":2300,
              "duzhik":2500,
              "kazakova":2200,
              "starovoytova":2400}
print(dictionary)
print(f"Зарплата Казаковой: {dictionary['kazakova']} рублей")
print(f"Зарплата Туцкой: {dictionary.get('tuckaya', 'неизвестно')} рублей")
dictionary["vovna"] = 2000
print(dictionary)
count = len(dictionary)
print(f"{count} сотрудников имеется в словаре")
print(f"Сотрудники: {dictionary.keys()}")
sumZp = sum(dictionary.values())/count
print(f"Средняя зарплата сотрудников: {sumZp} рублей")