class Train:
    def __init__(self, train_name, train_number, seats):
        self.train_name = train_name
        self.train_number = train_number
        self.seats = seats

    def book_ticket(self):
        if self.seats > 0:
            self.seats -= 1
            print("Your ticket has been booked.")
        else:
            print("Sorry, no seats are available.")

    def get_status(self):
        print("Train:", self.train_name)
        print("Train number:", self.train_number)
        print("Available seats:", self.seats)

    def get_train_info(self):
        print("Train information:")
        print(self.train_number, "-", self.train_name)

train = Train("Sample Express", "12345", 3)

train.get_train_info()
train.get_status()
train.book_ticket()
train.get_status()
