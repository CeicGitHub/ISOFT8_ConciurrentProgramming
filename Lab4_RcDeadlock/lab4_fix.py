
import threading, time, resources1

def recurso1():
    print("Paciente1: quiere SalaInfeccion")
    with resources1.SalaInfeccion:  # adquiere A
        print("Paciente1: adquirió SalaInfeccion")
        time.sleep(1)
        print("Paciente1: quiere SalaEmergencia")
        with resources1.SalaEmergencia:  # luego B
            print("Paciente1: adquirió SalaEmergencia")
            time.sleep(1)

def recurso2():
    print("Paciente2: quiere SalaEmergencia")
    with resources1.SalaEmergencia:  # adquiere B
        print("Paciente2: adquirió SalaEmergencia")
        time.sleep(1)
        print("Paciente2: quiere SalaInfeccion")
        with resources1.SalaInfeccion:  # luego A
            print("Paciente2: adquirió SalaInfeccion")
            time.sleep(1)

t1 = threading.Thread(target=recurso1)
t2 = threading.Thread(target=recurso2)
t1.start(); t2.start()
t1.join(); t2.join()
