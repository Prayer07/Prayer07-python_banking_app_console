class Bank:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount = 0):
        run = True
        while run:
            try:
                amount = int(input("Input amount: "))

                if amount < 10:
                    print("Can deposit lower than 100")
                else:
                    self.balance += amount
                    print(f"{self.name} have successfully deposited ₦{amount}")
                    # print(f"Balance: ₦{self.balance}")
                    self.check_bal()
                    run = False
            except ValueError:
                print("Error...!! \nInput a valid number")

    def withdraw(self, amount = 0):
        run = True
        while run:
            try:
                amount = int(input("Input amount: "))
                if amount > self.balance:
                    print("Insufficient balance")
                elif amount < 10:
                    print("Can withdraw lower than 100")
                else:
                    self.balance -= amount
                    print(f"{self.name} have successfully withdrawn ₦{amount}")
                    # print(f"Balance: ₦{self.balance}")
                    self.check_bal()
                    run = False
            except ValueError:
                print("Error...!! \nInput a valid number")

    def select(self, s = None):
        run = True
        while run:
            print("1: Deposit \n2: Withdraw \n3: Check Balance \n4: Exist")
            s = input("")
            if s == "1":
                self.deposit()
            elif s == "2":
                self.withdraw()
            elif s == "3":
                self.check_bal()
            elif s == "4":
                run = False
                print("Bye, see you later")

    def check_bal(self):
        print(f"Balance: ₦{self.balance}")

user1 = Bank("Prince", 1000)
user2 = Bank("Ezenwa", 900)

user1.select()