N = int(input())

phone_book = {}

for _ in range(N):
    data = input().split()
    phone, name = data
    if name in phone_book:
        phone_book[name].append(phone)
    else:
        phone_book[name] = [phone]

M = int(input())

for _ in range(M):
    requested_name = input()
    if requested_name in phone_book:
        print(" ".join(phone_book[requested_name]))
    else:
        print("Нет в телефонной книге")