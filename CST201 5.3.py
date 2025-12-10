
# Función para poder ingresar los datos de entrada con excepciones para evitar valores erroneos
def entry_values():
    print("\t\t##EN LOS SIGUIENTES CAMPOS INTRODUZCA INFORMACIÓN NÚMERICA PARA SUS AHORROS##\n")
    while True:
        try:
            savings = float(input("\nIntroduzca el monto de dinero que quiere depositar: $"))
            break
        except ValueError:
            print("\nDato invalido.Por favor intenta de nuevo!")
    while True:
        raw_rate =(input("\nIntroduzca la tasa de interés (como decimales, es decir, .07 para 7%): "))
        if "." not in raw_rate:
            print("\n La tasa debe ser un número decimal (ejemplo: .07).")
            continue
        try: 
            interestRate = float(raw_rate)
            break
        except ValueError:
            print("\nDato invalido.Por favor intenta de nuevo!")
    while True:
        try:
            years = int(input("\nIntroduzca el número de años para ahorrar el monto: "))
            if years <= 0:
                print("\nEl número de años debe ser mayor que cero.")
                continue
            break
        except ValueError:
            print("\nDato invalido.Por favor intenta de nuevo!")
    
    return savings, interestRate, years # Si los datos son correctos se retornan para su previo uso en las siguientes funciones

# función para mostrar los datos ingresados
def output_values(savings, years, interestRate):
    print("\n\n\n\t\t\t******INFORMACIÓN DE AHORRO******")
    print("\n\tEl deposito inicial es: $", format(savings,',.2f'), sep='')
    print("\tEl número de años para ahorrar el monto es:", years, "años")
    print("\tLa tasa de interés para calcular los ahorros anuales capitalizados es:", format(interestRate, '.2%'))
    print("\n")
    print("\t{0:6s} {1:>10s} {2:>12s} {3:>14s}{4:>14s}".format("   ", "Comienzo", "        ", "Total ", " Final"))
    print("\t{0:6s} {1:>10s} {2:>12s} {3:>14s}{4:>14s}".format("Año", "Saldo inicial ", "Interés", "Interés total", "Saldo final"))
    print("\t-------------------------------------------------------------")

# función que realiza los calculos, realiza un ciclo con los datos previamente retornadas y retorna nuevos valores
def calculate(savings, years, interestRate):
    totalInterest = 0.0
    
    for year in range(years):
        interest = savings * interestRate
        savings = savings + interest
        totalInterest = totalInterest + interest
        print("\t{0:2d}{1:14,.2f}{2:12,.2f}{3:>16,.2f}{4:>16,.2f}".format(year + 1, savings - interest, interest, totalInterest, savings))

    initialSavings = savings - totalInterest 
    totalReturn = totalInterest/initialSavings

    return initialSavings, totalInterest, totalReturn, savings

# Función que muestra los valores finales y utiliza los valores retornados de la anterior función
def final_output(initialSavings, totalInterest, totalReturn, years, savings):
    print("\n\n\tEl interés total en los ahorros por ", years, " años es: $", format(totalInterest,',.2f'), sep='')
    print("\tEl rendimiento total sobre el capital de $", format(initialSavings, ',.2f'), " el ahorro es: ", format(totalReturn, '.1%'), sep='')
    print("\tEl monto final en la cuenta de ahorro al final de los ", years, " años es: $", format(savings,',.2f'), sep='')

# Se configura una función main() para realizar un unico llamado de todas las funciones 
def main():
    savings, interestRate, years = entry_values()
    output_values(savings, years, interestRate)
    initialSavings, totalInterest, totalReturn, finalsavings = calculate(savings, years, interestRate)
    final_output(initialSavings, totalInterest, totalReturn, years, finalsavings)

main()
