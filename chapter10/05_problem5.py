from random import randint

class train:
    def __init__(self, Trainno):
        self.Trainno = Trainno

    def book(self, fro, to):
        print(f"Ticket is booked in train no: {self.Trainno} from {fro} to {to}")

    def getStatus(self):
        print(f"Train no: {self.Trainno} is running on time")

    def getFair(self, fro, to):
        print(f"Ticket fare in train no: {self.Trainno} from {fro} to {to}: {randint(22, 555)}")

t = train(12399)
t.book("Rampur", "Delhi")
t.getStatus()
t.getFair("Rampur", "Delhi")