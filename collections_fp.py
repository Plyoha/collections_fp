from functools import reduce

# ==========================================
# Завдання 1. Перетворення списку (map)
# ==========================================
numbers = [1, 2, 3, 4, 5]

# Через lambda
sq_lambda = list(map(lambda x: x**2, numbers))
double_lambda = list(map(lambda x: x * 2, numbers))
str_lambda = list(map(lambda x: str(x), numbers))

# Через окрему функцію
def to_sq(x): return x**2
sq_func = list(map(to_sq, numbers))

print(f"Task 1: Squares: {sq_lambda}")
print(f"Task 1: Double: {double_lambda}")
print(f"Task 1: Strings: {str_lambda}")


# ==========================================
# Завдання 2. Фільтрація (filter)
# ==========================================
numbers_2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even = list(filter(lambda x: x % 2 == 0, numbers_2))
gt_5 = list(filter(lambda x: x > 5, numbers_2))
mult_3 = list(filter(lambda x: x % 3 == 0, numbers_2))

print(f"Task 2: Even: {even}, >5: {gt_5}, Div by 3: {mult_3}")


# ==========================================
# Завдання 3. Агрегація (reduce)
# ==========================================
numbers_3 = [1, 2, 3, 4, 5]

sum_res = reduce(lambda acc, x: acc + x, numbers_3)
prod_res = reduce(lambda acc, x: acc * x, numbers_3)
max_res = reduce(lambda a, b: a if a > b else b, numbers_3)
min_res = reduce(lambda a, b: a if a < b else b, numbers_3)

print(f"Task 3: Sum: {sum_res}, Prod: {prod_res}, Max: {max_res}, Min: {min_res}")


# ==========================================
# Завдання 4. Map + Filter
# ==========================================
numbers_4 = [1, 2, 3, 4, 5, 6, 7, 8]

res_4 = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, numbers_4)))
print(f"Task 4: Even squares: {res_4}")


# ==========================================
# Завдання 5. Повний pipeline
# ==========================================
numbers_5 = [1, 2, 3, 4, 5, 6]

res_5 = reduce(lambda acc, x: acc + x, 
               map(lambda x: x * 10, 
                   filter(lambda x: x > 2, numbers_5)))
print(f"Task 5: Pipeline result: {res_5}")


# ==========================================
# Завдання 6. Обробка користувачів
# ==========================================
users = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 35},
    {"name": "Charlie", "age": 30}
]

names = list(map(lambda u: u["name"], users))
older_30 = list(filter(lambda u: u["age"] > 30, users))
avg_age = reduce(lambda acc, x: acc + x, map(lambda u: u["age"], users)) / len(users)

print(f"Task 6: Names: {names}, Older 30: {older_30}, Avg age: {avg_age}")


# ==========================================
# Завдання 7. Перетворення структури
# ==========================================
users_7 = [{"name": "Alice", "age": 25}]
formatted_users = list(map(lambda u: f"{u['name']} ({u['age']})", users_7))
print(f"Task 7: {formatted_users}")


# ==========================================
# Завдання 8. Обробка замовлень
# ==========================================
orders = [
    {"id": 1, "items": [100, 200]},
    {"id": 2, "items": [50, 50, 50]},
]

order_sums = list(map(lambda o: sum(o["items"]), orders))
total_orders_sum = sum(order_sums)
max_order = max(order_sums)

print(f"Task 8: Sums: {order_sums}, Total: {total_orders_sum}, Max: {max_order}")


# ==========================================
# Завдання 9. Flatten список
# ==========================================
data_9 = [[1, 2], [3, 4], [5]]
flattened = reduce(lambda acc, x: acc + x, data_9)
print(f"Task 9: Flattened: {flattened}")


# ==========================================
# Завдання 10. Обробка тексту
# ==========================================
words = ["apple", "banana", "kiwi"]

upper_words = list(map(lambda w: w.upper(), words))
long_words = list(filter(lambda w: len(w) > 4, words))
total_chars = reduce(lambda acc, w: acc + len(w), words, 0)

print(f"Task 10: Upper: {upper_words}, Long: {long_words}, Total chars: {total_chars}")


# ==========================================
# Завдання 11. Аналіз продажів
# ==========================================
sales = [100, 200, 300, 400]

discounted_sales = list(map(lambda s: s * 0.9, sales))
avg_sale = sum(discounted_sales) / len(discounted_sales)
max_sale = max(discounted_sales)

print(f"Task 11: Discounted: {discounted_sales}, Avg: {avg_sale}, Max: {max_sale}")


# ==========================================
# Завдання 12. Обробка даних e-commerce
# ==========================================
products = [
    {"name": "A", "price": 100},
    {"name": "B", "price": 200},
    {"name": "C", "price": 300}
]

# Знижка 20% -> ціна > 150 -> назви
res_12 = list(map(lambda p: p["name"], 
                 filter(lambda p: p["price"] * 0.8 > 150, products)))
print(f"Task 12: Products > 150 after discount: {res_12}")


# ==========================================
# Завдання 13. Functional Data Processing System
# ==========================================
transactions = [
    {"amount": 100, "currency": "USD"},
    {"amount": 200, "currency": "EUR"},
    {"amount": 150, "currency": "USD"},
]

def filter_usd(data):
    return filter(lambda t: t["currency"] == "USD", data)

def convert_to_uah(data):
    return map(lambda t: t["amount"] * 41.5, data)

def sum_all(data):
    return reduce(lambda acc, x: acc + x, data, 0)

def run_pipeline(data, steps):
    result = data
    for step in steps:
        result = step(result)
    return result

final_result = run_pipeline(transactions, [filter_usd, convert_to_uah, sum_all])
print(f"Task 13: Pipeline total (USD to UAH): {final_result}")

if __name__ == "__main__":
    print("\n--- All Collection Tasks Completed ---")