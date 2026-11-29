import random


class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            return None
        return self.items.pop(0)

    def peek(self):
        if self.is_empty():
            return None
        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0

    def select_and_announce_winner(self):
        """Remove entries through a randomly selected winner and return their name."""
        if self.is_empty():
            return None

        winner_index = random.randrange(len(self.items))

        # Remove the entries ahead of the winner in arrival order.
        for _ in range(winner_index):
            self.dequeue()

        return self.dequeue()