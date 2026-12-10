# Reflection 1:
# Python can repeat the same CSV processing steps automatically whenever new
# data arrives. Excel is convenient for visually exploring data and making
# quick manual edits, while Python is useful for repeatable processing.
# Reflection 2:
# A business could use an append-mode log to record daily sales reports.
# Append mode preserves previous entries instead of overwriting the history.

import csv
from pathlib import Path
from datetime import datetime

# Exercise 1 - Get the file
folder = Path(__file__).resolve().parent / 'data'
source = folder / 'sales.csv'

# Exercise 2 - Read and print raw rows
print('Exercise 2')
with open(source, newline='', encoding='utf-8-sig') as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# Exercise 3 - Skip the header
print('\nExercise 3')
with open(source, newline='', encoding='utf-8-sig') as f:
    reader = csv.reader(f)
    header = next(reader)
    print('Header:', header)
    rows = list(reader)
    for row in rows:
        print(row)

# Exercise 4 - Compute totals
print('\nExercise 4')
revenue = 0
for product, price, quantity in rows:
    price = float(price)
    quantity = int(quantity)
    total = price * quantity
    revenue += total
    print(f'{product}: {quantity} units x ${price:.2f} = ${total:.2f}')
print(f'Total revenue: ${revenue:.2f}')

# Exercise 5 - Filter and write
print('\nExercise 5')
count = 0
with open(folder / 'cleaned.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Product', 'Price', 'Qty', 'Total'])
    for product, price, quantity in rows:
        total = float(price) * int(quantity)
        if total > 100:
            writer.writerow([product, price, quantity, f'{total:.2f}'])
            count += 1
print(f'Rows written: {count} of {len(rows)}')

# Exercise 6 - csv.DictReader
print('\nExercise 6')
# csv.reader is useful for simple files with a fixed column order.
# DictReader is easier to read and works even if columns change order.
dict_total = 0
with open(source, newline='', encoding='utf-8-sig') as f:
    for row in csv.DictReader(f):
        price = float(row['price'])
        quantity = int(row['quantity'])
        total = price * quantity
        dict_total += total
        print(f"{row['product']}: {quantity} units x ${price:.2f} = ${total:.2f}")
print(f'Total revenue: ${dict_total:.2f}')
print('Totals match:', abs(dict_total - revenue) < 0.000001)

# Exercise 7 - Sales summary by product
print('\nExercise 7')
summary = {}
for product, price, quantity in rows:
    summary[product] = summary.get(product, 0) + float(price) * int(quantity)
for product in sorted(summary):
    print(f'{product}: ${summary[product]:.2f}')

# Exercise 8 - Append mode log
print('\nExercise 8')
with open(folder / 'run_log.txt', 'a', encoding='utf-8') as f:
    f.write(f'{datetime.now():%Y-%m-%d %H:%M:%S} | Total revenue: ${revenue:.2f}\n')
print('Run logged.')
