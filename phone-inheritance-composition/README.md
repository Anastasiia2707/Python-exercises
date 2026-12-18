# Polish version (English version below)

# Telefon, smartfon i tablet: dziedziczenie i kompozycja

Prosty projekt w Pythonie, który modeluje urządzenia: zwykły telefon,
smartfon i tablet. Projekt powstał w ramach nauki programowania obiektowego,
a w szczególności **dziedziczenia** i **kompozycji**.

## Klasy

### `Phone`: telefon
- Przechowuje numer telefonu (pole prywatne `__number`, odczyt przez
  właściwość `number`).
- `call(number)` wypisuje komunikat o nawiązaniu połączenia.

### `Screen`: ekran
- `print_message(msg)` wyświetla podany tekst.

### `Camera`: aparat
- `make_picture()` robi zdjęcie.

### `Smartphone`: smartfon (dziedziczy po `Phone`)
- Ma wszystko, co `Phone`, a dodatkowo numer alarmowy, ekran i aparat.
- **Sam tworzy** swój ekran (`Screen`) i aparat (`Camera`) w konstruktorze.
- `call(number, my_number)` nadpisuje metodę z `Phone`: korzysta z wersji
  rodzica (`super().call()`) i dodatkowo wyświetla informację na ekranie.
- `make_picture()` robi zdjęcie za pomocą swojego aparatu.
- `call_alarm()` wypisuje numer alarmowy.

### `Pen`: rysik
- Pusta klasa, która reprezentuje rysik przekazywany do tabletu.

### `Tablet`: tablet (dziedziczy po `Smartphone`)
- Ma wszystko, co `Smartphone` (a więc i `Phone`).
- `draw(pen, txt)` wyświetla na ekranie tekst „napisany” rysikiem.

## Hierarchia dziedziczenia

```
Phone
 └── Smartphone
      └── Tablet
```

Każda klasa niżej przejmuje metody i pola klasy wyżej i może dodawać własne
albo nadpisywać istniejące.

## Kompozycja

`Smartphone` sam tworzy swój ekran i aparat:

```python
self.__screen = Screen()
self.__camera = Camera()
```

Ekran i aparat są częścią smartfona i nie istnieją bez niego. Gdy smartfon
zostaje usunięty, jego ekran i aparat znikają razem z nim. Na tym polega
kompozycja.

Dla porównania: `Pen` jest przekazywany do metody `draw()` z zewnątrz.
Tablet tylko z niego korzysta, a rysik istnieje niezależnie od tabletu.

## Uruchomienie

Wymagany jest Python 3. Program nie potrzebuje dodatkowych bibliotek.

```bash
python main.py
```

## Przykładowy wynik

```
=== Test Phone ===
[PHONE] Wypełniono komunikat o nawiązaniu połączenia z +48111222333

=== Test Smartphone ===
[PHONE] Wypełniono komunikat o nawiązaniu połączenia z +48111222333
Screen wyświetla: Połączenie z numerem +48123456789 z numeru +48111222333
Camera robi zdjęcie!
Wywołuję call z numerem domyślnym alarm_number: 112

=== Test Tablet ===
[PHONE] Wypełniono komunikat o nawiązaniu połączenia z +48123456789
Screen wyświetla: Połączenie z numerem +48111222333 z numeru +48123456789
Camera robi zdjęcie!
Wywołuję call z numerem domyślnym alarm_number: 112
Screen wyświetla: pisanie rysikiem: Notatka testowa

=== Dowód kompozycji ===
Usuwam smartphone...
Screen i Camera też znikają razem ze Smartphone (kompozycja).
```

## Czego się nauczyłam

- jak tworzyć hierarchię klas za pomocą dziedziczenia,
- jak wywoływać metody klasy nadrzędnej przez `super()`,
- jak nadpisywać metody w klasach potomnych,
- czym kompozycja różni się od agregacji,
- jak ukrywać dane w klasie i udostępniać je przez `@property`.

# English version

# Phone, Smartphone and Tablet: Inheritance and Composition

A simple Python project that models devices: a basic phone, a smartphone
and a tablet. The project was created while learning object-oriented
programming, especially **inheritance** and **composition**.

## Classes

### `Phone`: phone
- Stores the phone number (private field `__number`, read through the
  `number` property).
- `call(number)` prints a message about connecting a call.

### `Screen`: screen
- `print_message(msg)` displays the given text.

### `Camera`: camera
- `make_picture()` takes a picture.

### `Smartphone`: smartphone (inherits from `Phone`)
- Has everything a `Phone` has, plus an emergency number, a screen and a camera.
- **Creates** its own screen (`Screen`) and camera (`Camera`) in the constructor.
- `call(number, my_number)` overrides the method from `Phone`: it uses the
  parent version (`super().call()`) and also displays information on the screen.
- `make_picture()` takes a picture with its own camera.
- `call_alarm()` prints the emergency number.

### `Pen`: stylus
- An empty class that represents a stylus passed to the tablet.

### `Tablet`: tablet (inherits from `Smartphone`)
- Has everything a `Smartphone` has (and therefore everything a `Phone` has).
- `draw(pen, txt)` displays text "written" with the stylus on the screen.

## Inheritance hierarchy

```
Phone
 └── Smartphone
      └── Tablet
```

Each class lower in the hierarchy inherits the methods and fields of the
class above it and can add its own or override existing ones.

## Composition

`Smartphone` creates its own screen and camera:

```python
self.__screen = Screen()
self.__camera = Camera()
```

The screen and the camera are parts of the smartphone and do not exist
without it. When the smartphone is deleted, its screen and camera disappear
together with it. This is what composition means.

For comparison: `Pen` is passed to the `draw()` method from outside.
The tablet only uses it, and the stylus exists independently of the tablet.

## How to run

Python 3 is required. The program does not need any additional libraries.

```bash
python main.py
```

## Example output

The program prints its messages in Polish.

```
=== Test Phone ===
[PHONE] Wypełniono komunikat o nawiązaniu połączenia z +48111222333

=== Test Smartphone ===
[PHONE] Wypełniono komunikat o nawiązaniu połączenia z +48111222333
Screen wyświetla: Połączenie z numerem +48123456789 z numeru +48111222333
Camera robi zdjęcie!
Wywołuję call z numerem domyślnym alarm_number: 112

=== Test Tablet ===
[PHONE] Wypełniono komunikat o nawiązaniu połączenia z +48123456789
Screen wyświetla: Połączenie z numerem +48111222333 z numeru +48123456789
Camera robi zdjęcie!
Wywołuję call z numerem domyślnym alarm_number: 112
Screen wyświetla: pisanie rysikiem: Notatka testowa

=== Dowód kompozycji ===
Usuwam smartphone...
Screen i Camera też znikają razem ze Smartphone (kompozycja).
```

## What I learned

- how to build a class hierarchy using inheritance,
- how to call parent class methods with `super()`,
- how to override methods in child classes,
- how composition differs from aggregation,
- how to hide data in a class and expose it with `@property`.
