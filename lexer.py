def lexer(formula):
    tokens = []
    i = 0
    while i < len(formula):
        char = formula[i]
        if char.isspace(): i += 1; continue
        
        if char in 'pqrs':
            tokens.append(('VAR', char)); i += 1
        elif char == '~':
            tokens.append(('NOT', '~')); i += 1
        elif char == '^':
            tokens.append(('AND', '^')); i += 1
        elif char == 'v':
            tokens.append(('OR', 'v')); i += 1
        elif char == '(':
            tokens.append(('LPAREN', '(')); i += 1
        elif char == ')':
            tokens.append(('RPAREN', ')')); i += 1
        elif char == '<' and formula[i:i+3] == '<->':
            tokens.append(('IFF', '<->')); i += 3
        elif char == '-' and formula[i:i+2] == '->':
            tokens.append(('IMP', '->')); i += 2
        
    prioridad = {'NOT': 4, 'AND': 3, 'OR': 2, 'IMP': 1, 'IFF': 0, 'LPAREN': -1}
    salida = []
    pila = []

    for tipo, valor in tokens:
        if tipo == 'VAR':
            salida.append((tipo, valor))
        elif tipo == 'LPAREN':
            pila.append((tipo, valor))
        elif tipo == 'RPAREN':
            while pila and pila[-1][0] != 'LPAREN':
                salida.append(pila.pop())
            pila.pop()
        else:
            while pila and prioridad.get(pila[-1][0], -1) >= prioridad[tipo]:
                salida.append(pila.pop())
            pila.append((tipo, valor))

    while pila:
        salida.append(pila.pop())
    return salida
    
def generar_combinaciones(variables):
    n=len(variables)
    combinaciones=[]
    for i in range(2**n):
        bits=bin(i)[2:].zfill(n)
        valores={}
        for j in range(n):
            valores[variables[j]]=bits[j]=='1'
        combinaciones.append(valores)
    return combinaciones

def evaluar(postfijo, valores):
    pila = []
    for tipo, valor in postfijo:
        if tipo == 'VAR':
            pila.append(valores[valor])
        elif tipo == 'NOT':
            val = pila.pop()
            pila.append(not val)
        else:
            der = pila.pop()
            izq = pila.pop()
            if tipo == 'AND': pila.append(izq and der)
            elif tipo == 'OR':  pila.append(izq or der)
            elif tipo == 'IMP': pila.append(not izq or der) 
            elif tipo == 'IFF': pila.append(izq == der)   
    return pila[0]
"""""
def evaluacion_completa(formula):
    try:
        postfijo=lexer(formula)
        combinaciones=generar_combinaciones()
        resultados=[]
        for valores in combinaciones:
            res=evaluar(postfijo,valores)
            resultados.append((valores,res))
        verdad_total=resultados.count(True)
        total_filas=len(resultados)
        
        if verdad_total==total_filas:
            return "Tautología"
        elif verdad_total==0:
            return "Contradicción"
        else:print("Contingencia")
        return resultados
    except Exception as e:
        return f"Error: {str(e)}"
    """""
def es_formula(formula):
    f=formula.replace(" ","")
    invalidos=['~~', '~^', '~v', '~-', '~<', '^^', 'vv', '^v', 'v^', '->^', '->v', 
            '()', '(^', '(v', '(-', '^)', 'v)', '->)', '<->)', 'pq', 'qp', 'qr', 'pr',
            "pp","qq","rr","ss","p~q","q~p","q~r","p~r","p~p","q~q","r~r","s~s","q(","p(","r(","s(",")p",")q",")r",")s","~)"
            ,"~ "]
    for pat in invalidos:
        if pat in f:
            return False
    if f[0] in "^v-><":
        return False
    if f[-1] in "^v-><":
        return False
     
    balance = 0
    for c in f:
        if c == '(': balance += 1
        if c == ')': balance -= 1
        if balance < 0: return False
    
    return balance == 0
    
def motor_de_evaluacion(formula_texto):
    
    try:
        if not es_formula(formula_texto):
            return "No es una fórmula"
        
        postfijo = lexer(formula_texto)
        
        variables_presentes = sorted(list(set([v for tipo, v in postfijo if tipo == 'VAR'])))
        
        filas = generar_combinaciones(variables_presentes)
        
        resultados = []
        
        encabezado = " | ".join(variables_presentes) + " | Resultado"
        print(encabezado)
        print("-" * len(encabezado))

        for valores in filas:
            res = evaluar(postfijo, valores)
            resultados.append(res)
            
            fila_str = " | ".join([str(int(valores[v])) for v in variables_presentes])
            print(f"{fila_str} | {int(res)}")
        
        if all(resultados):
            print("\nVeredicto: TAUTOLOGÍA")
        elif not any(resultados):
            print("\nVeredicto: CONTRADICCIÓN")
        else:
            print("\nVeredicto: CONTINGENCIA")

    except Exception as e:
        print(f"Error: {e}")
propo=" (r->(p->q))<->v((~pvq)->r)"      
print(motor_de_evaluacion(propo))
lsaddsa=[1,2,3,4,5]
