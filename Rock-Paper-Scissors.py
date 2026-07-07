import random

variants = ["камень", "ножницы", "бумага"]

while True:
    n = input("Ваш ход (камень, ножницы, бумага) или 'стоп' для выхода: ").lower()

    if n == 'стоп':
        break
    if n not in variants:
        print("Некорректный ввод, попробуйте снова.")
        continue

    a = random.choice(variants)
    print("Компьютер выбрал:", a)

    if n == a:
        print("Ничья!!!")
    elif (n == "камень" and a == "ножницы") or \
            (n == "ножницы" and a == "бумага") or \
            (n == "бумага" and a == "камень"):
        print("Победа!")
    else:
        print("Поражение.")
