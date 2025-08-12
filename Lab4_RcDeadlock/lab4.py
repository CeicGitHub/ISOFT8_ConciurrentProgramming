
#! This module "simule" a "behavorial--> .c like c language"
#! This module use like a callback the "resources" from resources.py using "import"

import resources

def recurso1():

    print("Paciente1: quiere SalaInfeccion")

    if  resources.SalaInfeccion:
        resources.SalaInfeccion = True
        print("Paciente1: adquirio SalaInfeccion")
        resources.time.sleep(10)
        print("Paciente1: quiere SalaEmergencia")

        if not resources.SalaEmergencia:
            resources.SalaEmergencia = True
            print("Paciente 1: adquirió SalaEmergencia")

            # trabajo con ambos recursos
            resources.SalaEmergencia = False
        else:
            print("Tarea 1: no puede adquirir recurso B (esperando)")
        resources.SalaInfeccion = False
    else:
        print("Tarea 1: no puede adquirir recurso A (esperando)")

def recurso2():
    print("Paciente2: quiere SalaEmergencia")
    if not resources.SalaEmergencia:
        resources.SalaEmergencia = True
        print("Paciente2: adquirió SalaEmergencia")
        resources.time.sleep(1)
        print("Paciente2: quiere SalaInfeccion")
        if not resources.SalaInfeccion:
            resources.SalaInfeccion = True
            print("Paciente2: adquirió SalaInfeccion")
            resources.SalaInfeccion = False
        else:
            print("Paciente2: no puede adquirir SalaInfeccion (esperando)")
        resources.SalaEmergencia = False
    else:
        print("Paciente2: no puede adquirir SalaEmergencia (esperando)")

#? Se imprimen las "condiciones" de cada función
recurso1()
recurso2()


