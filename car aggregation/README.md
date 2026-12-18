# Polish version (English version below)
# Symulacja samochodu: silnik i bak paliwa

Prosty projekt w Pythonie, który modeluje samochód złożony z silnika i baku
paliwa. Projekt powstał w ramach nauki programowania obiektowego, a w
szczególności **agregacji**, **enkapsulacji** i **właściwości (`@property`)**.

## Klasy

### `Engine`: silnik
- Przechowuje stan silnika (`running`: włączony lub wyłączony).
- Pole jest prywatne (`__running`), a dostęp do niego daje właściwość `running`.
- Setter sprawdza, czy podana wartość jest typu `bool`. Inną wartość odrzuca
  i wypisuje komunikat o błędzie.

### `FuelTank`: bak paliwa
- Przechowuje pojemność baku (`capacity`) i aktualny poziom paliwa
  (`current_level`). Oba pola są tylko do odczytu.
- Metoda `fill_up(amount_fuel)` tankuje paliwo i pilnuje, żeby:
  - ilość paliwa nie była ujemna,
  - paliwo nie przekroczyło pojemności baku. Jeśli przekroczy, program
    pokazuje, ile miejsca zostało.

### `Car`: samochód
- Dostaje gotowy silnik i bak w konstruktorze (agregacja).
- `fill_up(amount_fuel)` pozwala tankować tylko przy **wyłączonym** silniku.
- `turn_on_engine()` uruchamia silnik tylko wtedy, gdy w baku jest paliwo.
- `turn_off_engine()` wyłącza silnik.
- `info()` wypisuje stan silnika i poziom paliwa.

## Zasady działania

| Sytuacja                         | Wynik                       |
|----------------------------------|-----------------------------|
| Uruchomienie silnika bez paliwa  | Błąd: brak paliwa           |
| Tankowanie przy włączonym silniku| Błąd: najpierw wyłącz silnik|
| Tankowanie ponad pojemność baku  | Błąd: za mało miejsca       |
| Tankowanie ujemnej ilości        | Błąd: ilość nie może być ujemna |

## Agregacja

`Car` nie tworzy silnika ani baku sam, tylko dostaje je z zewnątrz:

```python
engine = Engine()
tank = FuelTank(capacity=50)
car = Car(engine, tank)
```

Silnik i bak istnieją niezależnie od samochodu. Samochód tylko z nich
korzysta. Na tym polega agregacja.

## Uruchomienie

Wymagany jest Python 3. Program nie potrzebuje dodatkowych bibliotek.

```bash
python main.py
```

## Przykładowy wynik

```
=== Test agregacji Car ===

Nie można uruchomić silnika - brak paliwa!
Zatankowano 30L. Aktualny poziom: 30L

=== Informacje o samochodzie ===
Stan silnika: wyłączony
Poziom paliwa: 30L / 50L
================================

Auto gotowe do jazdy

=== Informacje o samochodzie ===
Stan silnika: włączony
Poziom paliwa: 30L / 50L
================================

Błąd: Nie można tankować przy włączonym silniku!
Błąd: Nie można tankować przy włączonym silniku!

=== Informacje o samochodzie ===
Stan silnika: włączony
Poziom paliwa: 30L / 50L
================================

Auto wyłączone

=== Informacje o samochodzie ===
Stan silnika: wyłączony
Poziom paliwa: 30L / 50L
================================
```

## Czego się nauczyłam

- jak łączyć klasy za pomocą agregacji,
- jak ukrywać dane w klasie (pola prywatne z `__`),
- jak używać `@property` i setterów do kontroli dostępu do pól,
- jak sprawdzać poprawność danych przed ich zapisaniem,
- jak jedna klasa może korzystać z metod innych klas.

# English version

# Car Simulation: Engine and Fuel Tank

A simple Python project that models a car made of an engine and a fuel tank.
The project was created while learning object-oriented programming,
especially **aggregation**, **encapsulation** and **properties (`@property`)**.

## Classes

### `Engine`: engine
- Stores the engine state (`running`: on or off).
- The field is private (`__running`) and is accessed through the `running` property.
- The setter checks whether the given value is a `bool`. Any other value is
  rejected and an error message is printed.

### `FuelTank`: fuel tank
- Stores the tank capacity (`capacity`) and the current fuel level
  (`current_level`). Both fields are read-only.
- The `fill_up(amount_fuel)` method adds fuel and makes sure that:
  - the amount of fuel is not negative,
  - the fuel does not exceed the tank capacity. If it does, the program
    shows how much space is left.

### `Car`: car
- Receives a ready-made engine and fuel tank in its constructor (aggregation).
- `fill_up(amount_fuel)` allows refuelling only when the engine is **off**.
- `turn_on_engine()` starts the engine only if there is fuel in the tank.
- `turn_off_engine()` turns the engine off.
- `info()` prints the engine state and the fuel level.

## Rules

| Situation                              | Result                             |
|----------------------------------------|------------------------------------|
| Starting the engine without fuel       | Error: no fuel                     |
| Refuelling while the engine is running | Error: turn off the engine first   |
| Refuelling above the tank capacity     | Error: not enough space            |
| Refuelling a negative amount           | Error: amount cannot be negative   |

## Aggregation

`Car` does not create the engine or the fuel tank itself. It receives them
from outside:

```python
engine = Engine()
tank = FuelTank(capacity=50)
car = Car(engine, tank)
```

The engine and the fuel tank exist independently of the car. The car only
uses them. This is what aggregation means.

## How to run

Python 3 is required. The program does not need any additional libraries.

```bash
python main.py
```

## Example output

The program prints its messages in Polish.

```
=== Test agregacji Car ===

Nie można uruchomić silnika - brak paliwa!
Zatankowano 30L. Aktualny poziom: 30L

=== Informacje o samochodzie ===
Stan silnika: wyłączony
Poziom paliwa: 30L / 50L
================================

Auto gotowe do jazdy

=== Informacje o samochodzie ===
Stan silnika: włączony
Poziom paliwa: 30L / 50L
================================

Błąd: Nie można tankować przy włączonym silniku!
Błąd: Nie można tankować przy włączonym silniku!

=== Informacje o samochodzie ===
Stan silnika: włączony
Poziom paliwa: 30L / 50L
================================

Auto wyłączone

=== Informacje o samochodzie ===
Stan silnika: wyłączony
Poziom paliwa: 30L / 50L
================================
```

## What I learned

- how to connect classes using aggregation,
- how to hide data inside a class (private fields with `__`),
- how to use `@property` and setters to control access to fields,
- how to validate data before saving it,
- how one class can use the methods of other classes.
