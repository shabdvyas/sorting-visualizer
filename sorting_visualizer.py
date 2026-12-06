#!/usr/bin/env python3
"""
Sorting Visualizer
------------------
Watch classic sorting algorithms work step by step in your terminal.
Each array is drawn as text bars so you can see every swap, along
with comparison and swap counts for each algorithm.

Algorithms: Bubble Sort, Selection Sort, Insertion Sort,
            Merge Sort, Quick Sort

Usage:
    python sorting_visualizer.py           # interactive menu
    python sorting_visualizer.py --demo    # run all algorithms once
"""

import random
import sys
import time


def draw(arr: list[int], highlight: set[int] | None = None) -> None:
    highlight = highlight or set()
    max_val = max(arr) if arr else 1
    for i, value in enumerate(arr):
        bar = "#" * int(value / max_val * 40)
        marker = "*" if i in highlight else " "
        print(f"{marker} {value:>3} | {bar}")


def bubble_sort(arr: list[int], stats: dict, visualize: bool) -> list[int]:
    a = arr[:]
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            stats["comparisons"] += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                stats["swaps"] += 1
                swapped = True
                if visualize:
                    draw(a, {j, j + 1})
                    print()
                    time.sleep(0.05)
        if not swapped:
            break
    return a


def selection_sort(arr: list[int], stats: dict, visualize: bool) -> list[int]:
    a = arr[:]
    n = len(a)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            stats["comparisons"] += 1
            if a[j] < a[min_idx]:
                min_idx = j
        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
            stats["swaps"] += 1
            if visualize:
                draw(a, {i, min_idx})
                print()
                time.sleep(0.05)
    return a


def insertion_sort(arr: list[int], stats: dict, visualize: bool) -> list[int]:
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            stats["comparisons"] += 1
            if a[j] > key:
                a[j + 1] = a[j]
                stats["swaps"] += 1
                j -= 1
            else:
                break
        a[j + 1] = key
        if visualize:
            draw(a, {j + 1})
            print()
            time.sleep(0.05)
    return a


def merge_sort(arr: list[int], stats: dict, visualize: bool) -> list[int]:
    a = arr[:]

    def sort(lo: int, hi: int) -> None:
        if hi - lo <= 1:
            return
        mid = (lo + hi) // 2
        sort(lo, mid)
        sort(mid, hi)
        merged = []
        i, j = lo, mid
        while i < mid and j < hi:
            stats["comparisons"] += 1
            if a[i] <= a[j]:
                merged.append(a[i])
                i += 1
            else:
                merged.append(a[j])
                j += 1
        merged.extend(a[i:mid])
        merged.extend(a[j:hi])
        for k, value in enumerate(merged):
            if a[lo + k] != value:
                stats["swaps"] += 1
            a[lo + k] = value
        if visualize:
            draw(a, set(range(lo, hi)))
            print()
            time.sleep(0.05)

    sort(0, len(a))
    return a


def quick_sort(arr: list[int], stats: dict, visualize: bool) -> list[int]:
    a = arr[:]

    def sort(lo: int, hi: int) -> None:
        if lo >= hi:
            return
        pivot = a[hi]
        i = lo
        for j in range(lo, hi):
            stats["comparisons"] += 1
            if a[j] < pivot:
                a[i], a[j] = a[j], a[i]
                stats["swaps"] += 1
                i += 1
        a[i], a[hi] = a[hi], a[i]
        stats["swaps"] += 1
        if visualize:
            draw(a, {i})
            print()
            time.sleep(0.05)
        sort(lo, i - 1)
        sort(i + 1, hi)

    sort(0, len(a) - 1)
    return a


ALGORITHMS = {
    "Bubble Sort": bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
}


def run_algorithm(name: str, data: list[int], visualize: bool) -> None:
    stats = {"comparisons": 0, "swaps": 0}
    print(f"\n=== {name} ===")
    if visualize:
        print("Starting array:")
        draw(data)
        print()
    result = ALGORITHMS[name](data, stats, visualize)
    assert result == sorted(data), f"{name} produced a wrong result!"
    print(f"Sorted: {result}")
    print(f"Comparisons: {stats['comparisons']} | Swaps/moves: {stats['swaps']}")


def main() -> None:
    if "--demo" in sys.argv:
        data = [random.randint(5, 50) for _ in range(10)]
        print(f"Demo array: {data}")
        for name in ALGORITHMS:
            run_algorithm(name, data, visualize=False)
        return

    while True:
        print("\n--- Sorting Visualizer ---")
        names = list(ALGORITHMS)
        for i, name in enumerate(names, 1):
            print(f"{i}. {name}")
        print(f"{len(names) + 1}. Run all (no visualization)")
        print(f"{len(names) + 2}. Exit")
        try:
            choice = input("Choose an option: ").strip()
            size_input = None
            if choice.isdigit() and 1 <= int(choice) <= len(names) + 1:
                size_input = input("Array size (default 10): ").strip()
        except EOFError:
            print()
            break

        if not choice.isdigit():
            print("Invalid choice.")
            continue
        idx = int(choice)
        if idx == len(names) + 2:
            print("Goodbye!")
            break
        size = int(size_input) if size_input and size_input.isdigit() else 10
        size = max(2, min(size, 30))
        data = [random.randint(5, 50) for _ in range(size)]
        if idx == len(names) + 1:
            for name in names:
                run_algorithm(name, data, visualize=False)
        elif 1 <= idx <= len(names):
            run_algorithm(names[idx - 1], data, visualize=True)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
