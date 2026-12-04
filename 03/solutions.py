#!/bin/python3

# Approach
# use a ringbuffer-like movement and count steps until next stop is found

import os


def solution_03_1(data):
    # I'm thinking a  solution here using a set
    # first pass creates the set with tree positions
    # second pass runs each tree in set and checks for trees to the right. if found,
    # distance to lower positions is calculated and checked if exist. if yes, count
    # if no, continue

    trees = set()
    squares = 0
    maplen = data.find("\n")  # getting length of a line without reading all the data

    for idx_l, line in enumerate(data.split()):
        for idx_c, c in enumerate(line):
            if c == "#":
                # store position in set
                trees.add((idx_l, idx_c))

    # print(maplen)
    # print(data)
    # print(sorted(trees))

    for t in trees:
        squares += isSquare(trees, t, maplen)

    return squares


def solution_03_2(data):
    # Approach compares each tree with each other tree and check for x,y distanced trees,...
    # I can exclude trees left and above, i.e. the tree set must be sorted

    trees = set()
    squares = 0

    for idx_l, line in enumerate(data.split()):
        for idx_c, c in enumerate(line):
            if c == "#":
                # store position in set
                trees.add((idx_l, idx_c))

    sortedTrees = sorted(trees)
    t1 = 0
    t2 = 1

    # print(sortedTrees)
    while t1 < len(sortedTrees) - 1:
        while t2 < len(sortedTrees):
            dt_y = sortedTrees[t2][0] - sortedTrees[t1][0]
            dt_x = sortedTrees[t2][1] - sortedTrees[t1][1]

            pos1 = sortedTrees[t1]
            pos2 = sortedTrees[t2]
            pos3 = (pos1[0] + dt_x, pos1[1] - dt_y)
            pos4 = (pos3[0] + dt_y, pos3[1] + dt_x)

            # print(f"t1 = {t1} -> {sortedTrees[t1]}, t2 = {t2} -> {sortedTrees[t2]}, pos3 = {pos3}, pos4 = {pos4}")
            # square criterion: second tree is not left and
            if pos2[1] > pos1[1] and pos3 in trees and pos4 in trees:
                # print(f"square: {sortedTrees[t1]}{sortedTrees[t2]}{pos3}{pos4}")
                squares += 1
            t2 += 1
        t1 += 1
        t2 = t1 + 1

    return squares


def isSquare(trees, t, maplen):
    squares = 0
    lin = t[0]
    pos = t[1]
    dist = 1
    while pos + dist < maplen:
        if (lin, pos + dist) in trees:
            if (lin + dist, pos) in trees and (lin + dist, pos + dist) in trees:
                squares += 1
        dist += 1

    return squares


def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    inputFile = "./input.txt"
    # inputFile = './input_test.txt'

    with open(inputFile, "r", encoding="utf-8") as dataInput:
        data = dataInput.read()

    print(f"03_1 - {solution_03_1(data)}")
    print(f"03_2 - {solution_03_2(data)}")


if __name__ == "__main__":
    main()
