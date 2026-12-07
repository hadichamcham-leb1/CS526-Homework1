import sys

# The base used for every digit pass
BASE = 10

def read_values(text):
    # Return the integers in the text, one per line; reject bad input.
    values = []
    for line in text.splitlines():
        if line.strip():
            try:
                value = int(line)
            except ValueError:
                raise ValueError("not an integer: " + line.strip())
            if value < 0:
                raise ValueError("values must be non-negative")
            values.append(value)
    return values


def counting_sort_by_digit(values, place, base):
    # Return values stably sorted by one digit.
    counts = [0] * base
    for value in values:
        digit = (value // place) % base
        counts[digit] += 1
    # running totals: counts[d] = how many values have a digit <= d
    for digit in range(1, base):
        counts[digit] += counts[digit-1]
    output = [0] * len(values)
    for value in reversed(values):
        digit = (value // place) % base
        counts[digit] -= 1
        output[counts[digit]] = value
    return output


def radix_sort(values):
    # Return the values sorted by LSD radix sort, using a stable
    # counting sort for each digit.
    if not values:
        return []
    largest = max(values)
    place = 1
    while largest // place > 0:
        values = counting_sort_by_digit(values, place, BASE)
        place *= BASE
    return values


if __name__ == "__main__":
    try:
        text = sys.stdin.read()
    except UnicodeDecodeError:
        print("Error: input nor readable text")
    else:
        try:
            values = read_values(text)
        except ValueError as error:
            print("Error:", error)
        else:
            print("Original values:")
            print(values)
            print("Sorted values:")
            print(radix_sort(values))
