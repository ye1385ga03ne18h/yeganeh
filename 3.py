class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.is_active = True
        self._history = []
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):

        if not self.is_active:
            raise ValueError("Account is inactive.")

        if value < 0:
            raise ValueError("Balance cannot be negative.")

        self._balance = value

    def deposit(self, amount):

        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.balance = self.balance + amount

        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):

        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient balance.")

        self.balance = self.balance - amount

        self._history.append(f"Withdraw: {amount}")

    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"Account {self.owner} | Balance: {self.balance} Toman"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance!r})"

    def __eq__(self, other):

        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance == other.balance

    def __lt__(self, other):

        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance < other.balance

    def __add__(self, other):

        if not isinstance(other, BankAccount):
            return NotImplemented

        new_owner = self.owner + " & " + other.owner

        new_balance = self.balance + other.balance

        return BankAccount(new_owner, new_balance)

    def __iadd__(self, amount):

        self.deposit(amount)

        return self

    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance != 0

def main():

    account = BankAccount("sara", 5000)

    print("Account Information:")
    print(account)

    print("\nDeposit and Withdrawal Test:")

    try:
        account.deposit(2000)
        account.withdraw(1000)

    except ValueError as error:
        print("Error:", error)

    print("Transaction History:", account.history)

    print("Number of Transactions:", len(account))

    if len(account) > 0:
        print("First Transaction:", account[0])

    print("\nNegative Balance Test:")

    try:
        account.balance = -500

    except ValueError as error:
        print("Error:", error)

    acc2 = BankAccount("zahra", 3000)

    print("\nSecond Account:")
    print(acc2)

    print("\nComparison Test:")

    print("Are accounts equal?", account == acc2)

    print("Is the first account greater?", account > acc2)

    print("\nAddition Test:")

    acc3 = account + acc2

    print("New Account:")
    print(acc3)

    print("Account Representation:", repr(acc3))

    print("\nIn-place Addition Test:")

    try:
        account += 1000

        print(account)

        print("Updated History:", account.history)

    except ValueError as error:
        print("Error:", error)

    print("\nClose Account Test:")

    account.close_account()

    try:
        account.deposit(500)

    except ValueError as error:
        print("Error:", error)

    print("\nFloat Conversion Test:")

    print(float(account))

    print("\nBoolean Evaluation Test:")

    if account:
        print("The account is active and has a balance.")

    else:
        print("The account is inactive or has no balance.")

if __name__ == "__main__":
    main()