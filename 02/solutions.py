#!/bin/python3

# Approach
# use a ringbuffer-like movement and count steps until next stop is found

import os


def solution_02_2(data):
    # rearange the data and pipe through solution 1

    # count positions and create new data
    # using dict and append multiples in order 'rvbgyo'
    d = {}
    for c in data:
        if c in d:
            d[c] += 1
        else:
            d[c] = 1

    newData = []
    if "r" in d:
        newData += ["r"] * d["r"]
    if "v" in d:
        newData += ["v"] * d["v"]
    if "b" in d:
        newData += ["b"] * d["b"]
    if "g" in d:
        newData += ["g"] * d["g"]
    if "y" in d:
        newData += ["y"] * d["y"]
    if "o" in d:
        newData += ["o"] * d["o"]

    # technically the data type is different here, but it works with both list and string, so I won't be pedantic and create a new
    # string just for the sake of type safety - it is just a fun game :)
    return solution_02_1(newData)


def solution_02_1(data):

    position = "r"
    steps = 0

    for target in data:
        steps += moveTo(position, target)
        position = target

    return steps


def moveTo(currentPos, target):

    steps = 1
    pos = moveRight(currentPos)

    # run the ring thing
    while pos != target:
        steps += 1
        pos = moveRight(pos)

    # print(f"{steps} from {currentPos} to {target}")
    return steps


def moveRight(posLetter):
    # roygbv
    match posLetter:
        case "r":
            return "o"
        case "o":
            return "y"
        case "y":
            return "g"
        case "g":
            return "b"
        case "b":
            return "v"
        case "v":
            return "r"


def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    # ring buffer
    buffer = []
    for i in "roygbv":
        buffer.append(i)

    inputFile = "./input.txt"
    # inputFile = './input_test.txt'

    with open(inputFile, "r", encoding="utf-8") as dataInput:
        data = dataInput.read()

    print(f"02_1 - {solution_02_1(data)}")
    print(f"02_2 - {solution_02_2(data)}")


if __name__ == "__main__":
    main()
