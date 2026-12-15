class Phone:
    def __init__(self, number: str):  
        self.__number = number
    
    @property
    def number(self):
        return self.__number
    
    def call(self, number: str):
        print(f"[PHONE] Wypełniono komunikat o nawiązaniu połączenia z {number}")


class Screen:
    def print_message(self, msg: str):
        print(f"Screen wyświetla: {msg}")


class Camera:
    def make_picture(self):
        print("Camera robi zdjęcie!")


class Smartphone(Phone):
    def __init__(self, my_number: str, alarm_number: str):
        super().__init__(my_number)
        self.__alarm_number = alarm_number
        self.__screen = Screen()
        self.__camera = Camera()
    
    @property
    def alarm_number(self):
        return self.__alarm_number
    
    @property
    def screen(self):
        return self.__screen
    
    @property
    def camera(self):
        return self.__camera
    
    def call(self, number: str, my_number: str):
        super().call(my_number)
        self.__screen.print_message(f"Połączenie z numerem {number} z numeru {my_number}")
    
    def make_picture(self):
        self.__camera.make_picture()
    
    def call_alarm(self):
        print(f"Wywołuję call z numerem domyślnym alarm_number: {self.__alarm_number}")


class Pen:
    pass


class Tablet(Smartphone):
    def __init__(self, my_number: str, alarm_number: str):
        super().__init__(my_number, alarm_number)
    
    
    def draw(self, pen, txt: str):
        self.screen.print_message(f"pisanie rysikiem: {txt}")


# Testowanie klas
if __name__ == "__main__":
    print("=== Test Phone ===")
    phone = Phone("+48123456789")
    phone.call("+48111222333")
    
    print("\n=== Test Smartphone ===")
    smartphone = Smartphone("+48123456789", "112")
    smartphone.call("+48123456789", "+48111222333")
    smartphone.make_picture()
    smartphone.call_alarm()
    
    print("\n=== Test Tablet ===")
    tablet = Tablet("+48123456789", "112")
    tablet.call("+48111222333", tablet.number)
    tablet.make_picture()
    tablet.call_alarm()
    pen = Pen()
    tablet.draw(pen, "Notatka testowa")
    
    print("\n=== Dowód kompozycji ===")
    print("Usuwam smartphone...")
    del smartphone
    print("Screen i Camera też znikają razem ze Smartphone (kompozycja).")
