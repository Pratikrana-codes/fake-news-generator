

import random

persons = [
    "Rahul Sharma",
    "Amit Verma",
    "Priya Singh",
    "Rohit Kumar",
    "Neha Gupta",
    "Arjun Mehta",
    "Sneha Patel",
    "Vikash Yadav",
    "Ananya Roy",
    "Karan Malhotra"
]
actions = [
    "riding a buffalo",
    "flying a kite",
    "selling samosas",
    "drinking chai with a cow",
    "driving an auto",
    "sleeping on a railway platform",
    "dancing in a wedding",
    "selling vegetables",
    "fighting with a monkey",
    "eating pani puri",
    "riding a scooter without a helmet",
    "doing yoga on a bus",
    "playing cricket with kids",
    "washing a buffalo",
    "standing in a long ration queue"
]

places = [
    "New Delhi",
    "Mumbai",
    "Bengaluru",
    "Kolkata",
    "Raipur",
    "Hyderabad",
    "Chennai",
    "Pune",
    "Jaipur",
    "Lucknow"
]


def generate_news():
    print(f"{random.choice(persons)} {random.choice(actions)} in {random.choice(places)}")


running = True

while running:

    print("Do u want to print fake news: 1.Yes 2.No")

    choice = int(input())

    if choice == 1:
        generate_news()
    elif choice == 2:
        running = False