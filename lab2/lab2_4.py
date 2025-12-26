def square(a):
    p = 4*a
    s = a*a
    d = a*1.41
    return((p, s, d))
print(square(5))

def is_year_leap(year):
    if (year%4==0 and year%100!=0) or (year%400==0):
        return True
    else: 
        return False
    
print(is_year_leap(2000))
print(is_year_leap(2100))