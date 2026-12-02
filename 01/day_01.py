#!/bin/python3

# Approach
# rank the list and take top 3, multiply numbers, return
# rank the list and take last 3, multiply numbers, return

from collections import Counter
import os


def solution_01_1(data):
    mostCommonIDs = Counter(data).most_common(3)
    res = 1
    for i in [int(item[0]) for item in mostCommonIDs]:
        res = res * i
    return res


def solution_01_2(data):
    leastCommonIDs = Counter(data).most_common()[:-4:-1]
    res = 1
    for i in [int(item[0]) for item in leastCommonIDs]:
        res = res * i
    return res


def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    with open("./input.txt", "r", encoding="utf-8") as inputFile:
        data = inputFile.read().splitlines()

    print(f"01_1 - {solution_01_1(data)}")
    print(f"01_2 - {solution_01_2(data)}")


if __name__ == "__main__":
    main()
