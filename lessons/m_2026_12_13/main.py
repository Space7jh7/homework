def count_down(start):
    current = start
    while current > 0:
        yield current  # Возвращаем значение и "замораживаем" состояние
        current -= 1
#    return None

# Использование точно такое же
for number in count_down(5):
    print(number)  # 5, 4, 3, 2, 1