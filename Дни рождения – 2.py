N = int(input())

birthdays = {}

for _ in range(N):
    name, day, month = input().split()
    if month not in birthdays:
        birthdays[month] = []
    birthdays[month].append((int(day), name))

M = int(input())

for _ in range(M):
    request_month = input().strip()
    if request_month in birthdays:
        sorted_birthdays = sorted(birthdays[request_month], key=lambda x: (x[0], x[1]))

        output = ["{} {}".format(name, day) for day, name in sorted_birthdays]
        print(' '.join(output))
    else:
        print('')