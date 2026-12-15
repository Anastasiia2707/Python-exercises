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
