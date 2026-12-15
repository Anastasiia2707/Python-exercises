class Engine:
    def __init__(self):
        self.__running = False
    
    @property
    def running(self):
        return self.__running
    
    @running.setter
    def running(self, value):
        if isinstance(value, bool):
            self.__running = value
        else:
           print("running musi być typu bool")
    



class FuelTank:
    def __init__(self, capacity):
        self.__capacity = capacity
        self.__current_level = 0
    
    @property
    def capacity(self):
        return self.__capacity
    
    @property
    def current_level(self):
        return self.__current_level
    
    def fill_up(self, amount_fuel):
        if amount_fuel < 0:
            print("Błąd: Ilość paliwa nie może być ujemna")
            return
        
        if self.__current_level + amount_fuel <= self.__capacity:
            self.__current_level += amount_fuel
            print(f"Zatankowano {amount_fuel}L. Aktualny poziom: {self.__current_level}L")
        else:
            available_space = self.__capacity - self.__current_level
            print(f"Błąd: Nie można zatankować {amount_fuel}L.")
            print(f"Dostępne miejsce: {available_space}L (pojemność: {self.__capacity}L)")


class Car:
    def __init__(self, engine, tank):
        self.__engine = engine
        self.__tank = tank
    
    @property
    def engine(self):
        return self.__engine
    
    @property
    def tank(self):
        return self.__tank
    
    def fill_up (self, amount_fuel):
      if self.__engine.running:
        print("Błąd: Nie można tankować przy włączonym silniku!")
      else:
        self.__tank.fill_up(amount_fuel)


    def turn_on_engine(self):
          # silnik można uruchomić tylko jeśli jest paliwo
        if self.__tank.current_level > 0:
            self.__engine.running = True
            print("Auto gotowe do jazdy")
        else:
            print("Nie można uruchomić silnika - brak paliwa!")
    
    def turn_off_engine(self):
        self.__engine.running = False
        print("Auto wyłączone")
    
    def info(self):
        engine_status = "włączony" if self.__engine.running else "wyłączony"
        print("\n=== Informacje o samochodzie ===")
        print(f"Stan silnika: {engine_status}")
        print(f"Poziom paliwa: {self.__tank.current_level}L / {self.__tank.capacity}L")
        print(f"================================\n")


if __name__ == "__main__":
    engine = Engine()
    tank = FuelTank(capacity=50)
    car = Car(engine, tank)
    
    print("=== Test agregacji Car ===\n")
    
    car.turn_on_engine()
    
    car.fill_up(30)
    car.info()
    
    car.turn_on_engine()
    car.info()
    
    car.fill_up(25)
    
    car.fill_up(15)
    car.info()
    
    car.turn_off_engine()
    car.info()
