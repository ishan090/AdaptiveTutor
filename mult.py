
import random
import numpy as np
from timeit import default_timer as timer
import pickle
import os
import json


log_file = "log.pkl"
freq_file = "freq.pkl"
times_file = "times.pkl"
stat_file = "stats1.json"


def mult_ques(n, probs, freq):
    """
    Asks simple multiplication questions. n determines the range
    """
    if random.random() < 0.08:
        return random.choices([*range(1, n+1)], k=2)
    # print(len(probs))
    a = random.choices([*range(1, n+1)], k=1, weights=(probs**2)/(freq+0.0001)**0.5)[0]
    # print("done this")
    dependent_prob = np.zeros(n)
    dependent_prob[a-1] = sum(probs)/n
    dependent_prob += probs
    
    b = random.choices([*range(1, n+1)], k=1, weights=(dependent_prob**2)/(freq+0.0001)**0.5)[0]
    return a, b


def load_probs():
    if os.path.isfile(log_file):
        with open(log_file, "rb") as f:
            all_probs = pickle.load(f)
    else:
        all_probs = np.ones(20)
    return all_probs

def load_time():
    if os.path.isfile(times_file):
        with open(times_file, "rb") as f:
            all_probs = pickle.load(f)
    else:
        all_probs = np.zeros(20)
    return all_probs

def load_freq():
    if os.path.isfile(freq_file):
        with open(freq_file, "rb") as f:
            all_probs = pickle.load(f)
    else:
        all_probs = np.zeros(20)
    return all_probs

def load_stats():
    if os.path.isfile(stat_file):
        with open(stat_file, "r") as f:
            all_probs = json.load(f)
    else:
        all_probs = []
    return all_probs


def ask(thresh=10):

    print("Hello and Welcome to this Multiplication trainer")
    print("Here are some tips before you get started:")

    def display_tips():
        print("\tIf you can't find the product of two numbers a and b, choose the number you're")
        print("\tmore comfortable with to find the multiple closest to the other number.")
        print("\tE.g., if you can't solve 13 * 6, then you might remember 13 * 5, then you just have to add another 13 to it (quickly!)")
        print("\totherwise, you might recall 10 * 6 and 13 * 6 is the same as (10 * 6)  +  (3 * 6)")
        print("\tIf you don't remember the tables of both the numbers, then, bro, start adding from the closest multiple you remember.")
        print("\tThis program will make sure you don't add everything from a * 1 everytime you forget the multiple (noob)")
        print("\tThe idea behind this is to build a solid balance between memorizing tables and being able to use a limited set of tables")
        print("\tto multiply all kinds of numbers very quickly.")
    
    display_tips()
    print("IF you need to refer to the tips again, just type `info`")
    print("-"*30)

    all_probs = load_probs()
    freqs = load_freq()
    avg_time = load_time()
    stats = []
    
    stop = False
    input("Enter to Start: ")

    while True:
        
        a, b = mult_ques(20, all_probs, freqs)
        sol = a * b

        while True:
            start = timer()
            # print("start time:", start)
            x = input("\nWhat's the product of {} * {}?\n--> ".format(a, b))
            
            if x == "info":
                display_tips()
                input("Enter to Resume: ")
            elif x == "q":
                stop = True
                break
            elif x == "s":
                print((all_probs**2)/(freqs+0.0001)**0.5)
                print(freqs)
                print(avg_time)
                continue
            elif x == "lstat":
                stat = load_stats()
            elif x == "dstat":
                num = 1
                while os.path.isfile(f"stats{num}.json"):
                    num += 1
                with open(f"stats{num}.json", "w") as file:
                    json.dump(stats, file)
            elif x == "log":
                with open(log_file, "wb") as f:
                    pickle.dump(all_probs, f)
                with open(freq_file, "wb") as fr:
                    pickle.dump(freqs, fr)
                with open(times_file, "wb") as tf:
                    pickle.dump(avg_time, tf)
                print("Progress Saved")
            elif x == "reset":
                # resets the values for all_probs
                all_probs = np.ones(20)
            else:
                try:
                    x = int(x)
                    t = timer()
                    diff = t - start
                    # print("New time:", t, 'diff:', diff)
                    if x == sol:
                        factor = (1 - 0.1 + diff/thresh/10)
                        print("That's right. Move on.")
                    else:
                        factor = (1 + 0.3*diff/thresh)
                        print(f"Nope! {a} * {b} = {sol}! NEXT!")
                    print("factor:", factor)
                    all_probs[a-1] *= factor
                    all_probs[b-1] *= factor

                    # Update the average time taken
                    if diff < (30 * avg_time[a-1]) or avg_time[a-1] == 0:
                        avg_time[a-1] = (avg_time[a-1] * (freqs[a-1]) + diff) / (freqs[a-1]+1)
                    if b != a and (diff < (30 * avg_time[b-1]) or avg_time[b-1] == 0):
                        avg_time[b-1] = (avg_time[b-1] * (freqs[b-1]-1) + diff) / (freqs[b-1]+1)

                    # Update the frequencies
                    freqs[a-1] += 1
                    if a != b:
                        freqs[b-1] += 1
                    
                    stats.append([[a, b], diff, x == sol])
                    
                    break
                except ValueError as e:
                    print("ENTER an integer value only~")
        if stop:
            break
    print("Thanks for playing")


if __name__ == "__main__":
    ask()


