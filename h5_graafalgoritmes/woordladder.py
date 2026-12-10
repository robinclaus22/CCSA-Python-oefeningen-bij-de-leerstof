from collections import deque
import itertools # wachtrij in Python 

def precies_een_verschillend(w1,w2) -> bool:
    aantal_verschillen = 0
    for letter1, letter2 in zip(w1, w2):
        if letter1 != letter2:
            aantal_verschillen += 1

    return aantal_verschillen == 1        
    
def maak_graaf(woordenlijst) -> dict:
    # dict met lege burenset voor elk woord
    graaf = {woord: set() for woord in woordenlijst}
    # burenrelatie toevoegen
    # alle unieke woordencombinaties aflopen
    for woord1, woord2 in itertools.combinations(woordenlijst, 2):
        # toevoegen als buren indien 1 verschillend
        if precies_een_verschillend(woord1, woord2):
            graaf[woord1].add(woord2)
            # ongerichte graaf: burenrelaties zijn wederzijds
            graaf[woord2].add(woord1)
    return graaf

def kortste_pad(graaf,start) -> dict:
    voorgangers = {woord: None for woord in graaf.keys()}
    voorgangers[start] = start
    wachtrij = deque()
    wachtrij.append(start)
    while len(wachtrij) > 0:
        woord = wachtrij.popleft()
        if voorgangers[buur]:
            pass

def geef_pad(pred,stop) -> list:
    kortste_pad = [stop]
    # voorganger op kortste pad zoeken
    woord = stop
    while pred[woord] != woord:
        voorganger = pred[stop]
        kortste_pad.append(voorganger)
        woord = voorganger

    return kortste_pad

