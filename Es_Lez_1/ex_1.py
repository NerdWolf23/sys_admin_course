import math

#### Esercizio 1
#Stampa, in console, il tuo nome e il tuo cognome raccogliendoli con un input. Utilizza 2 variabili distinte e separate

myName = input()

print("ciao " + myName)



### Esercizio 2
#Calcola l'area e il perimetro di un rettangolo avente base = 6.9 e altezza = 5.2

b = 6.9
h = 5.2

p = 2 * (6.9 + 5.2)
a = 6.9 * 5.2

print("il perimetro del rettangolo è: " +  str(p) + ", e l'area è: " + str(a))


### Esercizio 3
#Calcola l'area e il perimetro del seguente triangolo rettangolo lato1 = 9 ; lato2 = 12; lato3 = 15.
#Dimostra il teorema di Pitagora. Verifica che la somma dei quadrati dei due lati sia uguale al quadrato del lato 3

c1 = 9
c2 = 12
ip = 15

p = 9 + 12 + 15
a = (12 * 9) / 2

bool = (math.pow(9,2) + math.pow(12,2)) == math.pow(15,2) 
print("il perimetro del triangolo è: " +  str(p) + ", e l'area è: " + str(a))

### Esercizio 4
#Calcola area e perimetro di una circonferenza di raggio 8.5

r = 8.5

p = 2 * math.pi * r
a = math.pi * math.pow(8.5,2)
print("il perimetro della circonferenza è: " +  str(p) + ", e l'area è: " + str(a))



