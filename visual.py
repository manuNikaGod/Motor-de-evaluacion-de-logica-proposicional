# visual.py
import tkinter as tk
from tkinter import ttk, messagebox
import lexer

class AppLogica:
    def __init__(self, root):
        self.root = root
        self.root.title("Tabla de Verdad - Lógica Proposicional")
        self.root.geometry("900x750")
        self.root.configure(bg="#2d2d2d")
        self.root.resizable(True, True)
        
        # Variables
        self.formula = tk.StringVar()
        
        # Frame principal
        main_frame = tk.Frame(root, bg="#2d2d2d")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # ==================== PANEL SUPERIOR (CALCULADORA) ====================
        panel_superior = tk.Frame(main_frame, bg="#3c3c3c", relief=tk.RAISED, bd=1)
        panel_superior.pack(fill=tk.X, pady=(0, 10))
        
        # Pantalla de fórmula
        tk.Label(panel_superior, text="FÓRMULA:", font=("Arial", 10, "bold"), 
                bg="#3c3c3c", fg="#ffffff").pack(anchor=tk.W, padx=10, pady=(10, 5))
        
        self.entry = tk.Entry(panel_superior, textvariable=self.formula, 
                              font=("Courier", 14), 
                              bg="#1e1e1e", fg="#00ff00",
                              relief=tk.SUNKEN, bd=2,
                              insertbackground="#ffffff")
        self.entry.pack(fill=tk.X, padx=10, pady=(0, 10), ipady=8)
        
        # Frame de botones - estilo calculadora
        botones_frame = tk.Frame(panel_superior, bg="#3c3c3c")
        botones_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        # Fila 1 - Variables
        fila1 = tk.Frame(botones_frame, bg="#3c3c3c")
        fila1.pack(fill=tk.X, pady=2)
        
        for var in ['p', 'q', 'r', 's']:
            btn = tk.Button(fila1, text=var, command=lambda x=var: self.insertar(x),
                           width=6, height=1, bg="#555555", fg="white",
                           font=("Arial", 12, "bold"), relief=tk.RAISED)
            btn.pack(side=tk.LEFT, padx=2, expand=True, fill=tk.X)
        
        # Fila 2 - Operadores básicos
        fila2 = tk.Frame(botones_frame, bg="#3c3c3c")
        fila2.pack(fill=tk.X, pady=2)
        
        ops_basicos = [("~", "~"), ("v", "v"), ("^", "^")]
        for texto, op in ops_basicos:
            btn = tk.Button(fila2, text=texto, command=lambda x=op: self.insertar(x),
                           width=6, height=1, bg="#007acc", fg="white",
                           font=("Arial", 12, "bold"), relief=tk.RAISED)
            btn.pack(side=tk.LEFT, padx=2, expand=True, fill=tk.X)
        
        # Fila 3 - Operadores avanzados
        fila3 = tk.Frame(botones_frame, bg="#3c3c3c")
        fila3.pack(fill=tk.X, pady=2)
        
        ops_avanzados = [("->", "->"), ("<->", "<->"), ("(", "(")]
        for texto, op in ops_avanzados:
            btn = tk.Button(fila3, text=texto, command=lambda x=op: self.insertar(x),
                           width=6, height=1, bg="#007acc", fg="white",
                           font=("Arial", 12, "bold"), relief=tk.RAISED)
            btn.pack(side=tk.LEFT, padx=2, expand=True, fill=tk.X)
        
        # Fila 4 - Paréntesis y acciones
        fila4 = tk.Frame(botones_frame, bg="#3c3c3c")
        fila4.pack(fill=tk.X, pady=2)
        
        btn_parent = tk.Button(fila4, text=")", command=lambda: self.insertar(")"),
                              width=6, height=1, bg="#007acc", fg="white",
                              font=("Arial", 12, "bold"), relief=tk.RAISED)
        btn_parent.pack(side=tk.LEFT, padx=2, expand=True, fill=tk.X)
        
        btn_limpiar = tk.Button(fila4, text="C", command=self.limpiar,
                               width=6, height=1, bg="#cc0000", fg="white",
                               font=("Arial", 12, "bold"), relief=tk.RAISED)
        btn_limpiar.pack(side=tk.LEFT, padx=2, expand=True, fill=tk.X)
        
        btn_evaluar = tk.Button(fila4, text="=", command=self.evaluar,
                               width=6, height=1, bg="#00cc00", fg="white",
                               font=("Arial", 12, "bold"), relief=tk.RAISED)
        btn_evaluar.pack(side=tk.LEFT, padx=2, expand=True, fill=tk.X)
        
        # ==================== PANEL DE EJEMPLOS RÁPIDOS (esquina superior derecha) ====================
        frame_ejemplos = tk.LabelFrame(main_frame, text=" EJEMPLOS RÁPIDOS ", 
                                       font=("Arial", 9, "bold"),
                                       bg="#2d2d2d", fg="#ffffff",
                                       relief=tk.GROOVE, bd=1)
        frame_ejemplos.pack(fill=tk.X, pady=(0, 10))
        
        ejemplos_frame = tk.Frame(frame_ejemplos, bg="#2d2d2d")
        ejemplos_frame.pack(pady=5)
        
        ejemplos_lista = [
            ("p v ~p", "Tautología"),
            ("p ^ ~p", "Contradicción"),
            ("p v q", "Contingencia"),
            ("p -> q", "Contingencia"),
            ("(p ^ q) -> p", "Tautología"),
            ("(r->(p->q))<->((~p v q)->r)", "Compleja")
        ]
        
        for i, (formula_ej, tipo) in enumerate(ejemplos_lista):
            color = "#a6e3a1" if tipo == "Tautología" else "#f38ba8" if tipo == "Contradicción" else "#fab387"
            btn = tk.Button(ejemplos_frame, text=formula_ej[:20] + ("..." if len(formula_ej) > 20 else ""),
                           command=lambda f=formula_ej: self.cargar_ejemplo(f),
                           width=20, height=1,
                           bg=color, fg="#1e1e2e",
                           font=("Arial", 8),
                           relief=tk.FLAT, cursor="hand2")
            btn.pack(side=tk.LEFT, padx=3, pady=2)
        
        # ==================== PANEL DE RESULTADOS (Tabla + Clasificación juntos) ====================
        frame_resultados = tk.LabelFrame(main_frame, text=" TABLA DE VERDAD Y CLASIFICACIÓN ", 
                                         font=("Arial", 11, "bold"),
                                         bg="#2d2d2d", fg="#ffffff",
                                         relief=tk.GROOVE, bd=1)
        frame_resultados.pack(fill=tk.BOTH, expand=True)
        
        # Contenedor para tabla y clasificación
        contenedor = tk.Frame(frame_resultados, bg="#2d2d2d")
        contenedor.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Tabla de verdad
        tabla_frame = tk.Frame(contenedor, bg="#2d2d2d")
        tabla_frame.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbars para la tabla
        scrollbar_y = ttk.Scrollbar(tabla_frame, orient="vertical")
        scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        scrollbar_x = ttk.Scrollbar(tabla_frame, orient="horizontal")
        scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.tree = ttk.Treeview(tabla_frame, 
                                 yscrollcommand=scrollbar_y.set,
                                 xscrollcommand=scrollbar_x.set,
                                 height=10)
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        scrollbar_y.config(command=self.tree.yview)
        scrollbar_x.config(command=self.tree.xview)
        
        # Configurar estilo de la tabla
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Treeview", 
                       background="#1e1e1e",
                       foreground="#ffffff",
                       fieldbackground="#1e1e1e",
                       font=("Arial", 10),
                       rowheight=25)
        style.configure("Treeview.Heading", 
                       background="#3c3c3c",
                       foreground="#ffffff",
                       font=("Arial", 11, "bold"))
        
        # Recuadro de clasificación (debajo de la tabla)
        frame_clasificacion = tk.Frame(contenedor, bg="#2d2d2d")
        frame_clasificacion.pack(fill=tk.X, pady=(10, 0))
        
        self.recuadro_clasificacion = tk.Frame(frame_clasificacion, bg="#3c3c3c", relief=tk.RAISED, bd=2)
        self.recuadro_clasificacion.pack(fill=tk.X, padx=5, pady=5)
        
        self.label_clasificacion = tk.Label(self.recuadro_clasificacion, text="", 
                                            font=("Arial", 16, "bold"),
                                            bg="#3c3c3c", fg="#ffffff")
        self.label_clasificacion.pack(pady=(10, 5))
        
        self.label_descripcion = tk.Label(self.recuadro_clasificacion, text="", 
                                          font=("Arial", 10),
                                          bg="#3c3c3c", fg="#cccccc")
        self.label_descripcion.pack(pady=(5, 10))
        
        self.label_stats = tk.Label(frame_clasificacion, text="", 
                                    font=("Arial", 9),
                                    bg="#2d2d2d", fg="#888888")
        self.label_stats.pack(pady=(0, 5))
    
    def insertar(self, valor):
        actual = self.entry.get()
        pos = self.entry.index(tk.INSERT)
        nuevo = actual[:pos] + valor + actual[pos:]
        self.entry.delete(0, tk.END)
        self.entry.insert(0, nuevo)
        self.entry.focus()
    
    def limpiar(self):
        self.entry.delete(0, tk.END)
        self.formula.set("")
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.label_clasificacion.config(text="")
        self.label_descripcion.config(text="")
        self.label_stats.config(text="")
        self.recuadro_clasificacion.config(bg="#3c3c3c")
        self.label_clasificacion.config(bg="#3c3c3c")
    
    def cargar_ejemplo(self, formula):
        self.formula.set(formula)
        self.entry.focus()
        self.evaluar()
    
    def evaluar(self):
        formula = self.formula.get().strip()
        if not formula:
            messagebox.showwarning("Advertencia", "Ingresa una fórmula")
            return
        
        # Validar si es fórmula bien formada
        if not lexer.es_formula(formula):
            self.label_clasificacion.config(text="❌ FÓRMULA INVÁLIDA", fg="#f38ba8")
            self.label_descripcion.config(text="La expresión no es una fórmula bien formada")
            self.recuadro_clasificacion.config(bg="#3a1e2e")
            self.label_clasificacion.config(bg="#3a1e2e")
            self.label_stats.config(text="")
            for item in self.tree.get_children():
                self.tree.delete(item)
            return
        
        try:
            # Limpiar tabla
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            # Procesar fórmula
            postfijo = lexer.lexer(formula)
            variables = sorted(list(set([v for tipo, v in postfijo if tipo == 'VAR'])))
            
            if not variables:
                messagebox.showwarning("Advertencia", "La fórmula no contiene variables")
                return
            
            # Configurar columnas
            columnas = variables + ["Resultado"]
            self.tree['columns'] = columnas
            self.tree['show'] = 'headings'
            
            for col in columnas:
                self.tree.heading(col, text=col)
                self.tree.column(col, width=80, anchor='center')
            
            # Evaluar
            combinaciones = lexer.generar_combinaciones(variables)
            resultados = []
            
            for valores in combinaciones:
                res = lexer.evaluar(postfijo, valores)
                resultados.append(res)
                fila = [int(valores[v]) for v in variables] + [int(res)]
                self.tree.insert('', 'end', values=fila)
            
            # Estadísticas
            verdad_total = sum(resultados)
            total_filas = len(resultados)
            falsos_total = total_filas - verdad_total
            
            self.label_stats.config(text=f"📊 Combinaciones: {total_filas} | 1 (V): {verdad_total} | 0 (F): {falsos_total}")
            
            # Clasificación
            if all(resultados):
                clasificacion = "🎉 TAUTOLOGÍA 🎉"
                descripcion = "Verdadero para todas las combinaciones"
                color = "#a6e3a1"
                bg_color = "#1e3a2e"
            elif not any(resultados):
                clasificacion = "❌ CONTRADICCIÓN ❌"
                descripcion = "Falso para todas las combinaciones"
                color = "#f38ba8"
                bg_color = "#3a1e2e"
            else:
                clasificacion = "⚠️ CONTINGENCIA ⚠️"
                descripcion = f"Verdadero en {verdad_total} caso(s) y falso en {falsos_total} caso(s)"
                color = "#fab387"
                bg_color = "#3a2e1e"
            
            self.label_clasificacion.config(text=clasificacion, fg=color)
            self.label_descripcion.config(text=descripcion)
            self.recuadro_clasificacion.config(bg=bg_color)
            self.label_clasificacion.config(bg=bg_color)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AppLogica(root)
    root.mainloop()