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


def merge(left, right):
    # Merge two sorted lists into one sorted list
    result = []
    i = 0
    j = 0
    # Always take the smaller front value; <= keeps equal values in order
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # One list is used up; the rest of the other one is already sorted
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(values):
    # A list of 0 or 1 values is already sorted
    if len(values) <= 1:
        return list(values)
    # Split in half, sort each half, then merge the two sorted halves
    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    return merge(left, right)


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
            print("\nSorted values (merge sort):")
            print(merge_sort(values))
