operatoren = ('+', '-', '*', '/')

def evalueer_postfix(expressie):
    stapel = []

    for element in expressie:
        if element in operatoren:
            getal1 = stapel.pop()
            getal2 = stapel.pop()
            if element == '*':
                stapel.append(getal1*getal2)
            elif element == '-':
                stapel.append(getal1-getal2)
            elif element == '+':
                stapel.append(getal1+getal2)
            elif element == '/':
                stapel.append(getal1/getal2)
            else: pass

        else:
            stapel.append(float(element))

    return stapel.pop()

def infix_naar_postfix(expressie):
    pass

def rekenmachine(s):
    pass

print(evalueer_postfix(["3", "5", "*"]))