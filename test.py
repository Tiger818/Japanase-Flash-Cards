def unique_in_order(sequence):
    result = []

    for letter in sequence:
        if not result or letter != result[-1]:
            result.append(letter)
    print(result)
    return

unique_in_order("AAaABBBBbbb")