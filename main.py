# Exercitiu wallet-app-transfer
# Neli Bordei

# 1. Cream utilizatorii si le punem bani in portofel
ana = 300
mihai = 150
dumitru = 500

print("La inceput:")
print("Ana are", ana, "lei")
print("Mihai are", mihai, "lei")
print("Dumitru are", dumitru, "lei")

# 2. Transfer de la Ana la Mihai 100 lei
ana = ana - 100
mihai = mihai + 100
print("Ana ii da lui Mihai 100 lei")

# 3. Transfer de la Dumitru la Ana 200 lei
dumitru = dumitru - 200
ana = ana + 200
print("Dumitru ii da Anei 200 lei")

# 4. Transfer de la Mihai la Dumitru 50 lei
mihai = mihai - 50
dumitru = dumitru + 50
print("Mihai ii da lui Dumitru 50 lei")

# 5. Afisam rezultatele
print("La final:")
print("Ana are", ana, "lei")
print("Mihai are", mihai, "lei")
print("Dumitru are", dumitru, "lei")