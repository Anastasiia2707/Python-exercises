class Owner:
    def __init__(self, name):
        self.__name = name
    
    @property
    def name(self):
        return self.__name
    
    @name.setter
    def name(self, value):
        self.__name = value


class Transaction:
    def __init__(self, is_deposit, amount):
        self.is_deposit = is_deposit
        self.amount = amount


class BankAccount:
    next_id = 1
    
    def __init__(self, owner):
        self.__owner = owner
        self.__balance = 0
        self.__id = BankAccount.next_id
        BankAccount.next_id += 1
        self.__transactions = []
    
    @property
    def owner(self):
        return self.__owner
    
    @owner.setter
    def owner(self, value):
        self.__owner = value
    
    @property
    def balance(self):
        return self.__balance
    
    @balance.setter
    def balance(self, value):
        self.__balance = value
    
    @property
    def id(self):
        return self.__id
    
    @property
    def transactions(self):
        return self.__transactions
    
    def deposit(self, amount):
        """Wpłata - zwiększa saldo i tworzy Transaction z is_deposit=True"""
        if amount > 0:
            self.__balance += amount
            transaction = Transaction(True, amount)
            self.__transactions.append(transaction)
            print(f"Wpłacono {amount} zł na konto {self.__id}. Nowy stan: {self.__balance} zł")
        else:
            print("Kwota wpłaty musi być większa od 0")
    
    def withdraw(self, amount):
        """Wypłata - zmniejsza saldo i tworzy Transaction z is_deposit=False"""
        if amount > 0:
            if self.__balance >= amount:
                self.__balance -= amount
                transaction = Transaction(False, amount)
                self.__transactions.append(transaction)
                print(f"Wypłacono {amount} zł z konta {self.__id}. Nowy stan: {self.__balance} zł")
            else:
                print(f"Niewystarczające środki na koncie {self.__id}")
        else:
            print("Kwota wypłaty musi być większa od 0")


class Bank:
    def __init__(self):
        self.__accounts = []
    
    @property
    def accounts(self):
        return self.__accounts
    
    def add_account(self, owner):
        new_account = BankAccount(owner)
        self.__accounts.append(new_account)
        return new_account.id
    
    def remove_account(self, id):
        for account in self.__accounts:
            if account.id == id:
                self.__accounts.remove(account)
                return
        print("Nie znaleziono konta")
    
    def get_account(self, id):
        for account in self.__accounts:
            if account.id == id:
                return account
        return None
    
    def deposit(self, id, amount):
        account = self.get_account(id)
        if account:
            account.deposit(amount)
        else:
            print("Nie znaleziono konta")
    
    def withdraw(self, id, amount):
        account = self.get_account(id)
        if account:
            account.withdraw(amount)
        else:
            print("Nie znaleziono konta")
    
    def raport_account(self):
        for account in self.accounts:
            print(
                "ID:", account.id,
                "Właściciel:", account.owner.name,
                "Saldo:", account.balance
            )
    
    def sort_accounts_list(self):
        for i in range(len(self.__accounts)):
            for j in range(i + 1, len(self.__accounts)):
                if self.__accounts[i].balance > self.__accounts[j].balance:
                    temp = self.__accounts[i]
                    self.__accounts[i] = self.__accounts[j]
                    self.__accounts[j] = temp
    
    def transaction_history(self, id):
        account = self.get_account(id)
        if account:
            for trans in account.transactions:
                typ = "Wpłata" if trans.is_deposit else "Wypłata"
                print(f"{typ}: {trans.amount}")
        else:
            print("Nie znaleziono konta")


# ============================================
# PRZYKŁAD: 10 kont i operacje
# ============================================

# Tworzenie banku
bank = Bank()

# Tworzenie 10 właścicieli
wlasciciele = [
    Owner("Jan Kowalski"),
    Owner("Anna Nowak"),
    Owner("Piotr Wiśniewski"),
    Owner("Maria Wójcik"),
    Owner("Krzysztof Kamiński"),
    Owner("Magdalena Lewandowska"),
    Owner("Tomasz Zieliński"),
    Owner("Katarzyna Szymańska"),
    Owner("Paweł Woźniak"),
    Owner("Joanna Dąbrowska")
]

# Tworzenie 10 kont
print("=== TWORZENIE 10 KONT ===")
konta_id = []
for wlasciciel in wlasciciele:
    id_konta = bank.add_account(wlasciciel)
    konta_id.append(id_konta)
    print(f"Utworzono konto ID: {id_konta} dla {wlasciciel.name}")

print("\n=== OPERACJE WPŁAT ===")
bank.deposit(konta_id[0], 1000)
bank.deposit(konta_id[1], 1500)
bank.deposit(konta_id[2], 500)
bank.deposit(konta_id[3], 2000)
bank.deposit(konta_id[4], 750)
bank.deposit(konta_id[5], 1200)
bank.deposit(konta_id[6], 300)
bank.deposit(konta_id[7], 1800)
bank.deposit(konta_id[8], 900)
bank.deposit(konta_id[9], 1100)

print("\n=== OPERACJE WYPŁAT ===")
bank.withdraw(konta_id[0], 200)
bank.withdraw(konta_id[1], 500)
bank.withdraw(konta_id[3], 300)
bank.withdraw(konta_id[5], 400)
bank.withdraw(konta_id[7], 800)

print("\n=== DODATKOWE WPŁATY ===")
bank.deposit(konta_id[2], 1000)
bank.deposit(konta_id[4], 250)
bank.deposit(konta_id[6], 700)

print("\n=== RAPORT WSZYSTKICH KONT (przed sortowaniem) ===")
bank.raport_account()

print("\n=== SORTOWANIE KONT WEDŁUG SALDA ===")
bank.sort_accounts_list()

print("\n=== RAPORT WSZYSTKICH KONT (po sortowaniu) ===")
bank.raport_account()

print("\n=== HISTORIA TRANSAKCJI - Konto Jana (ID: 1) ===")
bank.transaction_history(konta_id[0])

print("\n=== HISTORIA TRANSAKCJI - Konto Marii (ID: 4) ===")
bank.transaction_history(konta_id[3])

print("\n=== PRÓBA WYPŁATY WIĘKSZEJ NIŻ SALDO ===")
bank.withdraw(konta_id[6], 5000)

print("\n=== USUWANIE KONTA ===")
print(f"Usuwam konto Pawła (ID: {konta_id[8]})")
bank.remove_account(konta_id[8])

print("\n=== RAPORT PO USUNIĘCIU KONTA PAWŁA ===")
bank.raport_account()
