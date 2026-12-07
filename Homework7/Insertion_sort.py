import sys


def read_values(text):
    # Turn the input text into a list of integers, one per line
    values = []
    for line in text.splitlines():
        if line.strip():
            try:
                values.append(int(line))
            except ValueError:
                raise ValueError("not an integer: " + line.strip())
    if not values:
        raise ValueError("the input contains no integers")
    return values

def insertion_sort(values):
    # Work on a copy so the original order can still be printed
    data = list(values)
    # Data[0..i-1] is always the sorted part; insert data[i] into it
    for i in range(1, len(data)):
        current = data[i]
        j = i - 1
        # Shift every larger value one place to the right
        while j >= 0 and data[j] > current:
            data[j + 1] = data[j]
            j -= 1
        # The gap that is left is the right place for the current value
        data[j + 1] = current
    return data


if __name__ == "__main__":
    try:
        text = sys.stdin.read()
    except UnicodeDecodeError:
        print("Error: input is not readable text")
    else:
        try:
            values = read_values(text)
        except ValueError as error:
            print("Error:", error)
        else:
            print("Original values:")
            print(values)
            print("\nSorted values (insertion sort):")
            print(insertion_sort(values))