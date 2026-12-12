import module

module.add(1,2)

module.fun()


from module import add, fun

add(1,2)


from module import sum as new_sum

new_sum(1,2)



from module import * # вот так делать НЕ следует

print(__name__)

"""
def add(a, b):
    return a + b

def fun():
    return 1
"""

#

def fun():
    return 2

#

from module import *
"""
def add(a, b):
    return a + b

def fun():
    return 1
"""
    
# print(fun())




# Циркулярный импорт