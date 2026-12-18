# Polish version (English version below)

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

# English version

# Random Symbol Stream Generator

A simple Python project that generates random digits in different number
systems and prints them as streams of a given length. The project was
created while learning decorators in Python.

## What the program does

The program generates symbols in four number systems:

| Number system | Symbol range | Function                |
|---------------|--------------|-------------------------|
| Binary        | 0–1          | `generate_bin_symbol()` |
| Octal         | 0–7          | `generate_oct_symbol()` |
| Decimal       | 0–9          | `generate_dec_symbol()` |
| Hexadecimal   | 0–F          | `generate_hex_symbol()` |

These single symbols are used to build streams: sequences of random digits
printed on one line and separated by tabs.

## Decorators

The project uses two custom decorators:

- **`@stream_maker`** turns a function that returns one symbol into a function
  that takes the stream length and prints that many symbols.
- **`@protocol_wrapper`** wraps the stream with `START` and `STOP` markers,
  like a frame in a simple data transmission protocol.

Decorators can be combined. They are applied from the bottom up:

```python
@protocol_wrapper
@stream_maker
def protocol_hex():
    return generate_hex_symbol()
```

First `@stream_maker` creates the stream, and then `@protocol_wrapper`
adds the `START` / `STOP` frame around it.

## Available functions

**Streams:**
- `stream_bin(n)`
- `stream_oct(n)`
- `stream_dec(n)`
- `stream_hex(n)`

**Streams in a protocol frame:**
- `protocol_bin(n)`
- `protocol_oct(n)`
- `protocol_dec(n)`
- `protocol_hex(n)`

The argument `n` is the number of symbols to generate.

## How to run

Python 3 is required. The program does not need any additional libraries.

```bash
python zadanie_python_1.py
```

## Example output

The symbols are random, so every run gives a different result.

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

## What I learned

- how decorators and the `@` syntax (syntactic sugar) work,
- how to combine several decorators on one function,
- how the `if __name__ == "__main__":` block works,
- how to generate random numbers with the `random` module,
- how to convert numbers to hexadecimal with the `format()` function.
