def calc():

    expression = input()
    expression.strip()

    if "*" in expression:
        a,b = expression.split("*")
        res = float(a) * float(b)

    if "+" in expression:
        a,b = expression.split("+")
        res = float(a) + float(b)

    if "-" in expression:
        a,b = expression.split("-")
        res = float(a) - float(b)

    if "/" in expression:
        a,b = expression.split("/")
        res = float(a) / float(b)

    if "^" in expression:
        a,b = expression.split("^")
        res = float(a) ** float(b)

    return res

def main():
    loop = 1
    while(loop):
        try:
            res = calc()
            loop = 0
        except:
            print("Erro! O formato correto é:\n<X (op) Y>")
            
    print(res)
    
    

if __name__ == "__main__":
    main()