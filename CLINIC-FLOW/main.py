import csv
import sys

# -------------------------------
# LOGIN
# -------------------------------

import json

def load_config():
    with open("config.json", "r") as file:
        config = json.load(file)
    return config

def login():
    attempts = 3

    while attempts > 0:
        username = input("Usuario: ")
        password = input("Contraseña: ")

        if check_credentials(username, password):
            print("\n¡Ingreso exitoso!\n")
            return True
        else:
            attempts -= 1
            print(f"Credenciales incorrectas. Intentos restantes: {attempts}")

    print("Has alcanzado los intentos máximos permitidos. Saliendo del sistema.")
    return False


def check_credentials(username, password):
    try:
        with open("usuarios.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] == username and row[1] == password:
                    return True
    except FileNotFoundError:
        print("Usuario no encontrado")

    return False

# -------------------------------
# DOCTORS
# -------------------------------

def create_doctor():
    id = input("ID doctor: ")
    name = input("Nombre: ")
    specialty = input("Especialidad: ")
    status = "Disponible"

    with open("doctors.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([id, name, specialty, status])

    print("Doctor creado exitosamente\n")


def list_doctors():
    try:
        with open("doctors.csv", "r") as file:
            reader = csv.reader(file)
            print("\n--- Lista de doctores ---")
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("No se encontraron doctores")


# -------------------------------
# APPOINTMENTS
# -------------------------------

def create_appointment():
    appointment_id = input("ID de cita: ")
    patient_name = input("NOmbre del paciente: ")
    doctor_id = input("ID del doctor: ")
    date = input("Fecha (DD-MM-YYYY): ")
    status = "Activa"

    with open("appointments.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([appointment_id, patient_name, doctor_id, date, status])

    print("Cita creada exitosamente")


def list_appointments():
    try:
        with open("appointments.csv", "r") as file:
            reader = csv.reader(file)
            print("\n--- Lista de citas ---")
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("No se encontraron citas")
        
def export_appointments():
    try:
        with open("appointments.csv", "r") as source_file:
            reader = csv.reader(source_file)

            with open("appointments_report.csv", "w", newline="") as report_file:
                writer = csv.writer(report_file)

                for row in reader:
                    writer.writerow(row)

        print("Citas exportadas exitosamente")

    except FileNotFoundError:
        print("Citas no encontradas")

# -------------------------------
# MENU
# -------------------------------

def main_menu():
    while True:
        print("\n--- BIENVENIDO ---")
        print("\n MENÚ CLINIC FLOW \n")
        print("1. Crear doctor")
        print("2. Listar doctores")
        print("3. Crear citas")
        print("4. Listar citas")
        print("5. Exportar citas(CSV)")
        print("6. Salir\n")

        option = input("Selecciona una opción: ")

        if option == "1":
            create_doctor()
        elif option == "2":
            list_doctors()
        elif option == "3":
            create_appointment()
        elif option == "4":
            list_appointments()
        elif option == "5":
            export_appointments()
        elif option == "6":
            print("Hasta pronto")
            break
        else:
            print("Opción inválida")


# -------------------------------
# MAIN
# -------------------------------

def main():
    if login():
        main_menu()
    else:
        sys.exit()


main()
