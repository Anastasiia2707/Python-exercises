# Prosty system bankowy

Projekt w Pythonie, który symuluje bank z kontami klientów. Program pozwala
zakładać i usuwać konta, wpłacać i wypłacać pieniądze, sortować konta według
salda i przeglądać historię transakcji. Projekt powstał w ramach nauki
programowania obiektowego i pracy z listami obiektów.

## Klasy

### `Owner`: właściciel konta
- Przechowuje imię i nazwisko właściciela (właściwość `name`).

### `Transaction`: transakcja
- Zapisuje jedną operację na koncie:
  - `is_deposit`: `True` dla wpłaty, `False` dla wypłaty,
  - `amount`: kwota.

### `BankAccount`: konto bankowe
- Ma właściciela, saldo, unikalny numer ID i listę transakcji.
- Numer ID nadawany jest automatycznie dzięki zmiennej klasowej `next_id`,
  która rośnie o 1 przy każdym nowym koncie.
- `deposit(amount)`: wpłata. Kwota musi być większa od 0.
- `withdraw(amount)`: wypłata. Kwota musi być większa od 0 i nie może
  przekraczać salda.
- Każda udana operacja zapisuje się jako obiekt `Transaction`.

### `Bank`: bank
- Przechowuje listę wszystkich kont.

| Metoda                     | Co robi                                         |
|----------------------------|-------------------------------------------------|
| `add_account(owner)`       | Zakłada nowe konto i zwraca jego ID             |
| `remove_account(id)`       | Usuwa konto o podanym ID                        |
| `get_account(id)`          | Zwraca konto o podanym ID albo `None`           |
| `deposit(id, amount)`      | Wpłaca pieniądze na wybrane konto               |
| `withdraw(id, amount)`     | Wypłaca pieniądze z wybranego konta             |
| `raport_account()`         | Wypisuje ID, właściciela i saldo każdego konta  |
| `sort_accounts_list()`     | Sortuje konta rosnąco według salda              |
| `transaction_history(id)`  | Wypisuje historię wpłat i wypłat danego konta   |

## Powiązania między klasami

```
Bank
 └── lista BankAccount
       ├── Owner
       └── lista Transaction
```

- `Bank` **sam tworzy** konta w `add_account()` i zarządza nimi.
- Konto **sam tworzy** obiekty `Transaction` przy każdej operacji.
- `Owner` jest tworzony poza bankiem i tylko przypisywany do konta.

## Sortowanie

Sortowanie kont jest napisane ręcznie, bez użycia `sort()` ani `sorted()`.
Program porównuje każde konto z każdym kolejnym i zamienia je miejscami,
jeśli pierwsze ma większe saldo. Dzięki temu konta ustawiają się od
najmniejszego do największego salda.

## Uruchomienie

Wymagany jest Python 3. Program nie potrzebuje dodatkowych bibliotek.

```bash
python main.py
```

Program tworzy 10 kont, wykonuje na nich wpłaty i wypłaty, a następnie
pokazuje raporty, sortowanie, historię transakcji, próbę zbyt dużej wypłaty
i usunięcie konta.

## Przykładowy wynik (fragmenty)

```
=== RAPORT WSZYSTKICH KONT (po sortowaniu) ===
ID: 1 Właściciel: Jan Kowalski Saldo: 800
ID: 6 Właściciel: Magdalena Lewandowska Saldo: 800
ID: 9 Właściciel: Paweł Woźniak Saldo: 900
ID: 2 Właściciel: Anna Nowak Saldo: 1000
ID: 7 Właściciel: Tomasz Zieliński Saldo: 1000
ID: 8 Właściciel: Katarzyna Szymańska Saldo: 1000
ID: 5 Właściciel: Krzysztof Kamiński Saldo: 1000
ID: 10 Właściciel: Joanna Dąbrowska Saldo: 1100
ID: 3 Właściciel: Piotr Wiśniewski Saldo: 1500
ID: 4 Właściciel: Maria Wójcik Saldo: 1700

=== HISTORIA TRANSAKCJI - Konto Jana (ID: 1) ===
Wpłata: 1000
Wypłata: 200

=== PRÓBA WYPŁATY WIĘKSZEJ NIŻ SALDO ===
Niewystarczające środki na koncie 7
```

## Czego się nauczyłam

- jak przechowywać i przeszukiwać listę obiektów,
- jak automatycznie nadawać unikalne ID za pomocą zmiennej klasowej,
- jak zapisywać historię operacji jako osobne obiekty,
- jak sprawdzać poprawność danych przed wykonaniem operacji,
- jak samodzielnie napisać algorytm sortowania.
