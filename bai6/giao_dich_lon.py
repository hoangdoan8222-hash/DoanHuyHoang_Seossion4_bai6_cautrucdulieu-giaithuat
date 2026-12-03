def largest(transactions):

    if len(transactions) == 0:
        return None

    if len(transactions) == 1:
        return transactions[0]

    largest_rest = largest(transactions[1:])

    if transactions[0] > largest_rest:
        return transactions[0]
    return largest_rest

june = [150000, 2500000, 49000, 1000000, 320000]
print("Largest transaction in June:", largest(june))
print("One transaction:", largest([75000]))
print("No transactions this month:", largest([]))
growing = [10000 * k for k in range(1, 31)]
print("30 increasing transactions:", largest(growing))
