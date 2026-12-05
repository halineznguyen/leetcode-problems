def flag_duplicates(transactions):
    last_time = {}
    flagged = []
    for i, (time, card, amount) in enumerate(transactions):
        key = (card, amount)
        if key in last_time and time <= 10:
            flagged.append(i)
        last_time[key] = time

    return flagged

transactions = [(0,"C1",50000), (3,"C2",50000), (8,"C1",50000), (25,"C1",50000), (30,"C1",20000)]
print(flag_duplicates(transactions))