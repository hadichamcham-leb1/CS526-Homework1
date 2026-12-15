import sys
import heapq

def main():
    data = sys.stdin.read().split()

    n = int(data[0])
    threshold = int(data[1])
    drain = int(data[2])

    # Every second value starting at index 3 is an appearance time,
    # every second value starting at index 4 is an initial size.
    times = list(map(int, data[3:3 + 2 * n:2]))
    sizes = list(map(int, data[4:4 + 2 * n:2]))

    # Heapq is a min-heap, so we store negative priorities to get the largest crack first.
    # Priority = initial size - appearance time. All waiting cracks grow by 1 per time unit,
    # so this number never changes while a crack waits, and it keeps their order correct.
    max_heap = []

    water_level = 0         # Floodwater in the village right now
    max_water_level = 0     # Highest water level reached so far
    total_crack_size = 0    # Sum of the current sizes of all unfixed cracks

    current_time = 0        # The next time unit that has not been processed yet
    i = 0                   # Index of the next crack that has not appeared yet

    while i < n or max_heap:

        # If nothing is waiting, no water comes in until the next crack appears,
        # so we jump straight to that time and drain the whole gap in one step.
        if not max_heap:
            gap = times[i] - current_time
            water_level = max(0, water_level - gap * drain)
            current_time = times[i]

        # Step 1: all cracks that appear at current_time (several can appear together).
        while i < n and times[i] == current_time:
            heapq.heappush(max_heap, -(sizes[i] - times[i]))
            total_crack_size += sizes[i]        # A new crack has its initial size
            i += 1

        # Step 2: Fix the crack with the largest current size (always one is available here).
        priority = -heapq.heappop(max_heap)
        total_crack_size -= priority + current_time    # Real current size = priority + time

        # Step 3: Water update, never below zero.
        water_level = max(0, water_level + total_crack_size - drain)
        max_water_level = max(max_water_level, water_level)

        # Step 4: Flood check (equal to the threshold already counts as a flood).
        if water_level >= threshold:
            print("FLOOD")
            print(current_time)
            print(water_level)
            return

        # Step 5: Every remaining crack grows by 1 at the end of the time unit.
        total_crack_size += len(max_heap)
        current_time += 1

    print("SAFE")
    print(max_water_level)


main()


