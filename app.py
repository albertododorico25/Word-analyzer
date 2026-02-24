
percorso = input("Inserisci il percorso del file txt: ")

with open(percorso, 'r') as f:
    testo = f.read()

tot_caratteri = len(testo)

tot_punteggiatura = testo.count(',') + testo.count('.') + testo.count(';') + testo.count(':') + testo.count('!') + testo.count('?')

tot_spazi = testo.count(' ')

parole = testo.lower().split()
tot_parole = len(parole)

if parole:
    piu_lunga = max(parole, key=len)
    piu_corta = min(parole, key=len)

    conteggio = {}
    for p in parole:
        if p in conteggio:
            conteggio[p] += 1
        else:
            conteggio[p] = 1

    piu_frequente = max(conteggio, key=conteggio.get)
else:
    piu_lunga = piu_corta = piu_frequente = "nessuna"


print(f"Caratteri tot: {tot_caratteri}")
print(f"Punteggiatura: {tot_punteggiatura}")
print(f"Spazi: {tot_spazi}")
print(f"Parole totali: {tot_parole}")
print(f"Parola piu lunga: {piu_lunga}")
print(f"Parola piu corta: {piu_corta}")
print(f"Parola piu frequente: {piu_frequente}")
