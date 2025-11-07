
import json


def load_stats(filename):
    with open(filename) as file:
        data = json.load(file)
    return data


def main(n=20):
    d = load_stats("stats2.json")
    nums = {i: {} for i in range(1, n+1)}
    for i in d:
        for j in range(len(d[0])):
            if d[2] == False:
                nums[d[0][j]][d[0][1-j]] = 
