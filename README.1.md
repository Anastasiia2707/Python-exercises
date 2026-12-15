# Generator losowych strumieni symboli

Prosty projekt w Pythonie, który losuje cyfry w różnych systemach liczbowych
i wypisuje je jako strumienie o zadanej długości. Projekt powstał w ramach
nauki dekoratorów w Pythonie.

## Co robi program

Program losuje symbole w czterech systemach liczbowych:

| System       | Zakres symboli | Funkcja                 |
|--------------|----------------|-------------------------|
| Dwójkowy     | 0–1            | `generate_bin_symbol()` |
| Ósemkowy     | 0–7            | `generate_oct_symbol()` |
| Dziesiętny   | 0–9            | `generate_dec_symbol()` |
| Szesnastkowy | 0–F            | `generate_hex_symbol()` |

Z tych pojedynczych symboli budowane są strumienie, czyli ciągi losowych
cyfr wypisywane w jednej linii i oddzielone tabulatorem.

## Dekoratory

Projekt wykorzystuje dwa własne dekoratory:

- **`@stream_maker`** zamienia funkcję, która zwraca jeden symbol, w funkcję
  przyjmującą długość strumienia i wypisującą tyle symboli, ile podano.
- **`@protocol_wrapper`** otacza strumień znacznikami `START` i `STOP`,
  tak jak ramka w prostym protokole transmisji danych.

Dekoratory można łączyć. Nakładane są od dołu do góry:

```python
@protocol_wrapper
@stream_maker
def protocol_hex():
    return generate_hex_symbol()
```

Najpierw `@stream_maker` tworzy strumień, a potem `@protocol_wrapper`
dodaje do niego ramkę `START` / `STOP`.

## Dostępne funkcje

**Strumienie:**
- `stream_bin(n)`
- `stream_oct(n)`
- `stream_dec(n)`
- `stream_hex(n)`

**Strumienie w ramce protokołu:**
- `protocol_bin(n)`
- `protocol_oct(n)`
- `protocol_dec(n)`
- `protocol_hex(n)`

Argument `n` to liczba symboli do wylosowania.

## Uruchomienie

Wymagany jest Python 3. Program nie potrzebuje żadnych dodatkowych bibliotek.

```bash
python zadanie_python_1.py
```

## Przykładowy wynik

Symbole są losowe, więc każde uruchomienie da inny wynik.

```
Test stream_dec:
3	8	1	0	6

Test stream_hex:
A	4	F	0	9

Test protocol_bin:
START	1	0	0	1	1	STOP

Test protocol_oct:
START	7	2	5	0	3	STOP
```

## Czego się nauczyłam

- jak działają dekoratory i zapis `@` (syntactic sugar),
- jak łączyć kilka dekoratorów na jednej funkcji,
- jak działa blok `if __name__ == "__main__":`,
- jak losować liczby za pomocą modułu `random`,
- jak zamieniać liczby na zapis szesnastkowy funkcją `format()`.
