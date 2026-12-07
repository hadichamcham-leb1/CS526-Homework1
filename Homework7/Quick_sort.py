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


def partition(data, low, high):
    # Use the middle element as the pivot and move it out of the way
    middle = (low + high) // 2
    data[middle], data[high] = data[high], data[middle]
    pivot = data[high]
    # Data[low..boundary-1] holds the values smaller than the pivot
    boundary = low
    for i in range(low, high):
        if data[i] < pivot:
            data[i], data[boundary] = data[boundary], data[i]
            boundary += 1
    # Put the pivot between the smaller values and the rest
    data[boundary], data[high] = data[high], data[boundary]
    return boundary


def quick_sort_range(data, low, high):
    # Sort data[low..high] in place; 0 or 1 values are already sorted
    if low < high:
        pivot_index = partition(data, low, high)
        # The pivot is now in its final place; sort both sides
        quick_sort_range(data, low, pivot_index - 1)
        quick_sort_range(data, pivot_index + 1, high)


def quick_sort(values):
    # Work on a copy so the original order can still be printed
    data = list(values)
    quick_sort_range(data, 0, len(data) - 1)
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
            print("\nSorted values (quick sort):")
            print(quick_sort(values))
