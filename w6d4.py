
# Importa la libreria math per usare costanti matematiche come pi greco (math.pi)
import math
# Definisce una funzione chiamata "perimetro"
def perimetro():
    # Questi sono i messaggi di benvenuto con spiegazione per iniziare
    print("Benvenuto! Questo programma ti aiuterà a calcolare il perimetro di alcune figure geometriche")
    print("Scegli una figura tra le seguenti")
    print(" 1- Quadrato")
    print(" 2- Rettangolo")
    print(" 3- Cerchio")
    print('Inserire la scelta')  
    
    # Axquisisce la scelta dell'utente e la converte in intero
    scelta = int(input(">>> "))
    # Se l'utente ha scelto 1 (quadrato)
    if scelta == 1:
        print("Hai scelto di calcolare il perimetro del quadrato")
        # Chiede all'utente la lunghhezza del lato
        lato = float(input('Inserisci il valore del lato del quadrato '))
        # Calcola e mostra il perimetro (tramite la formula lato*4)
        print("Il perimetro del quadrato, che ha un lato di", lato, "è:", lato*4)
    # Se l'utente ha scelto 2 (rettangolo)   
    elif scelta == 2:
        print("Hai scelto di calcolare il perimetro del rettangolo") 
        # Chiede all'utente il valore della base 
        base = float(input('Inserisci il valore della base '))
        # Chiede all'utente il valore dell'altezza
        altezza = float(input('Inserisci il valore dell altezza '))
        # Calcola e mostra il perimetro (con la formula 2*(base+altezza)
        print("Il perimetro del rettangolo, che ha la base di", base, " e altezza di", altezza, "è: " ,base*2 + 2*altezza)
    # Se l'utente ha scelto 3 (cerchio)    
    elif scelta == 3:
         print("Hai scelto di calcolare la circonferenza del cerchio")
         # Chiede all'utente il valore del raggio 
         r = float(input('Inserisci il valore del raggio '))
         # Calcola e mostra la circonferenza (con la fromula 2* r* 3.14)
         print("Il perimetro del cerchio,che ha un raggio di",r, "è", 2* r* math.pi)
    # Se l'input non è 1, 2, o 3, viene avvisato l'utente dell'errore     
    else:
        print ("Inserire una scelta valida")

# Chiamata per eseguire la funzione
perimetro()



                               

 