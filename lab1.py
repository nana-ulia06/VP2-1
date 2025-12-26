i = int(input('input int: '))
f = float(input('input double: '))
print(i+f)
print(i-f)
print(i*f)
print(i/f)
print(round((i/f),2))
if i%2 == 0 :
    print('i четное')
else:
    print('i нечетное')

str = str(input('input stroke: '))
print(len(str))
print(str.upper())
digit = any(char.isdigit() for char in str)
print(digit)
part = len(str)//2
sec = str[:part]
print(sec)

numbers = [1,2,3,4,5]
print(numbers)
print(numbers[4])
numbers.insert(5,6)
print(numbers)
numbers_count = numbers.count(2)
print(numbers_count)
numbers.sort()
print(numbers)

str1 = str(input('input stroke: '))
words = str1.split()
print(len(words))

for i in range(11, 20):
    print(i)