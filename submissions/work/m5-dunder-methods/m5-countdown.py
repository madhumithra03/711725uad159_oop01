
class Countdown:
    def __init__(self, start):
        self.current = start

    # Return the iterator itself
    def __iter__(self):
        return self

    # Return the next number
    def __next__(self):
        if self.current <= 0:
            raise StopIteration

        number = self.current
        self.current -= 1
        return number


for n in Countdown(3):
    print(n)

print("Lift off!")
