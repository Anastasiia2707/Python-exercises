#Dodałam syntactic sugar do dekoratorów dla zwiększenia oceny 
import random

def generate_bin_symbol():
    x = random.randint(0, 1)
    return x

def generate_dec_symbol():
    x = random.randint(0, 9)
    return x
     
def generate_hex_symbol():
    x = random.randint(0, 15)          
    return format(x, 'X')

# Wyjście ósemkowe (zadanie 3)
def generate_oct_symbol():
    x = random.randint(0, 7)
    return x

def stream_maker(generator):
    def wrapper(length):
        for i in range(length):
            print(generator(), end='\t')
    return wrapper

# Zadanie 1 - strumienie z użyciem @stream_maker
@stream_maker
def stream_dec():
    return generate_dec_symbol()

@stream_maker
def stream_bin():
    return generate_bin_symbol()

@stream_maker
def stream_hex():
    return generate_hex_symbol()

@stream_maker
def stream_oct():
    return generate_oct_symbol() #Zadanie 3

def protocol_wrapper(stream_function):
    def wrapper(length):
        print("START", end='\t')
        stream_function(length)
        print("STOP")
    return wrapper

#Zadanie 2 (oprócz ostatniego)
@protocol_wrapper
@stream_maker
def protocol_dec():
    return generate_dec_symbol()

@protocol_wrapper
@stream_maker
def protocol_bin():
    return generate_bin_symbol()

@protocol_wrapper
@stream_maker
def protocol_hex():
    return generate_hex_symbol()

@protocol_wrapper
@stream_maker
def protocol_oct():
    return generate_oct_symbol() #Zadanie 3

if __name__ == "__main__":
    print("Test stream_dec: ")
    stream_dec(5)
    print("\n")
    
    print("Test stream_bin: ")
    stream_bin(5)
    print("\n")
    
    print("Test stream_hex: ")
    stream_hex(5)
    print("\n")
    
    print("Test protocol_dec: ")
    protocol_dec(5)
    print()
    
    print("Test protocol_bin: ")
    protocol_bin(5)
    print()
    
    print("Test protocol_hex: ")
    protocol_hex(5)
    print()
    
    print("Test protocol_oct: ")
    protocol_oct(5)
