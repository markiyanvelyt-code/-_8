# Створюємо список (Iterable)
x = ["I", "am", "coding", "and", "learning"]

# Перетворюємо список на ітератор (Iterator)
# Це відповідає схемі: iter(x) або x.__iter__()
my_iterator = iter(x)

# Отримуємо елементи один за одним за допомогою next()
print(next(my_iterator))  # Виведе: I
print(next(my_iterator))  # Виведе: am
print(next(my_iterator))  # Виведе: coding
print(next(my_iterator))  # Виведе: and
print(next(my_iterator))  # Виведе: learning

# Наступний виклик next() викличе помилку StopIteration,
# оскільки елементи закінчилися.
