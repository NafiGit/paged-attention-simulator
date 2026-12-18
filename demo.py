"""Toy allocator: contiguous reservation vs paged blocks. Units are token slots."""
import math

CAPACITY = 64
MAX_LEN = 16  # contiguous mode reserves this much per request
BLOCK = 4
LENGTHS = [5, 9, 3, 12, 6, 7, 2, 10, 4, 8]  # actual tokens per request


def admit(lengths, reserve):
    """Admit requests in order until the next reservation does not fit."""
    used = reserved = admitted = 0
    for n in lengths:
        need = reserve(n)
        if reserved + need > CAPACITY:
            break
        admitted, used, reserved = admitted + 1, used + n, reserved + need
    return admitted, used, reserved - used


def contiguous_size(n):
    return MAX_LEN


def paged_size(n):
    return math.ceil(n / BLOCK) * BLOCK


def largest_hole(free_slots):
    best = run = 0
    previous = None
    for slot in sorted(free_slots):
        run = run + 1 if previous == slot - 1 else 1
        best, previous = max(best, run), slot
    return best


def fragmentation(request=24):
    """Fill memory with four 16-slot requests, free the 1st and 3rd, ask again."""
    free = set(range(0, 16)) | set(range(32, 48))
    return {
        "free": len(free),
        "largest_hole": largest_hole(free),
        "contiguous_fits": largest_hole(free) >= request,
        "paged_fits": paged_size(request) <= len(free),
    }


def main():
    for name, reserve in (("contiguous", contiguous_size), ("paged", paged_size)):
        admitted, used, wasted = admit(LENGTHS, reserve)
        print(f"{name:<10} admitted={admitted} used={used} wasted={wasted}")
    print("fragmentation, request=24:", fragmentation())


if __name__ == "__main__":
    main()
