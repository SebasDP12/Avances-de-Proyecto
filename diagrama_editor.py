import tkinter as tk
from tkinter import scrolledtext, messagebox
from translator import generar_codigo_c, generar_codigo_asm
from executor import ejecutar_c

class Bloque:
    def __init__(self, tipo, contenido=""):
        self.tipo = tipo
        self.contenido = contenido

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Generador de Diagramas a C/ASM")
        self.bloques = []

        tk.Label(root, text="Contenido del bloque:").pack()
        self.entry = tk.Entry(root, width=40)
        self.entry.pack()

        tk.Button(root, text="Agregar PRINT", command=lambda: self.agregar_bloque("print")).pack(pady=2)
        tk.Button(root, text="Agregar ASSIGN (x=5)", command=lambda: self.agregar_bloque("assign")).pack(pady=2)
        tk.Button(root, text="Agregar IF (x>0)", command=lambda: self.agregar_bloque("if")).pack(pady=2)
        tk.Button(root, text="Agregar WHILE (x<10)", command=lambda: self.agregar_bloque("while")).pack(pady=2)
        tk.Button(root, text="Generar y ejecutar", command=self.generar).pack(pady=5)

        tk.Label(root, text="Código C:").pack()
        self.text_c = scrolledtext.ScrolledText(root, width=70, height=10)
        self.text_c.pack()

        tk.Label(root, text="Código ASM:").pack()
        self.text_asm = scrolledtext.ScrolledText(root, width=70, height=10)
        self.text_asm.pack()

        tk.Label(root, text="Salida del programa:").pack()
        self.text_out = scrolledtext.ScrolledText(root, width=70, height=5)
        self.text_out.pack()

    def agregar_bloque(self, tipo):
        contenido = self.entry.get()
        if contenido.strip() == "":
            messagebox.showwarning("Aviso", "El contenido no puede estar vacío.")
            return
        self.bloques.append(Bloque(tipo, contenido))
        messagebox.showinfo("Bloque agregado", f'Se agregó: {tipo}("{contenido}")')

    def generar(self):
        codigo_c = generar_codigo_c(self.bloques)
        codigo_asm = generar_codigo_asm(self.bloques)
        salida = ejecutar_c(codigo_c)

        self.text_c.delete("1.0", tk.END)
        self.text_c.insert(tk.END, codigo_c)

        self.text_asm.delete("1.0", tk.END)
        self.text_asm.insert(tk.END, codigo_asm)

        self.text_out.delete("1.0", tk.END)
        self.text_out.insert(tk.END, salida)
