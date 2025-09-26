from tkinter import *
from tkinter import messagebox

root = Tk()

# Raíz
#-----------------------------------------------------------------------------#
root.title("Calculadora")
root.resizable(0, 0)

# Variables globales
#-----------------------------------------------------------------------------#
panttxt = StringVar()
numLabel = StringVar()
num_g = 0
signo = ""

# Pantalla
#-----------------------------------------------------------------------------#
pantFrame = Frame(root, relief=SUNKEN, bd=20)
pantFrame.pack(side="top", fill="x")

pantalla = Label(pantFrame, textvariable=panttxt, anchor="se")
pantalla.config(height=2, bg="white", font=("Arial", 45))
pantalla.pack(side="bottom", fill="x")

num_glabel = Label(pantFrame, textvariable=numLabel, anchor="nw")
num_glabel.config(width=10, height=1, bg="white", font=("Arial", 20))
num_glabel.pack(side="top", fill="x")

# Funciones
#-----------------------------------------------------------------------------#

# Impresión de caracter en pantalla
def imprimir(boton):

    if "." in panttxt.get() and boton == ".":
        pass
        
    elif boton == "." and not panttxt.get():
        panttxt.set(panttxt.get() + "0.")

    else: 
        if len(panttxt.get()) < 10:
            panttxt.set(panttxt.get() + boton)
        else:
            messagebox.showinfo("Error", "No es posible procesar un número mayor a 10 dígitos.")

# Eliminación de caracteres en pantalla
def eliminar(boton):

    global num_g
    global signo

    if boton == "C":
        panttxt.set(panttxt.get()[:-1])

    elif boton == "CA":
        panttxt.set("")
        numLabel.set("")
        num_g = 0
        signo = ""

    else:
        panttxt.set("")

# Calculo de la operación
def calcular(signo, num_pant, num_guard):

    if num_pant and num_guard and signo:

        if signo == "/":
            resultado = num_guard / num_pant

        elif signo == "*":
            resultado = num_guard * num_pant

        elif signo == "-":
            resultado = num_guard - num_pant

        elif signo == "+":
            resultado = num_guard + num_pant

        if len(str(round(resultado, 2))) < 10:
            panttxt.set(round(resultado, 2))
        else:
            messagebox.showinfo("Error", "No es posible procesar un número mayor a 10 dígitos.")

# Ejecución de acción de caracter especial
def action(boton):

    global num_g
    global signo

    if boton == "CA" or boton == "C":
        eliminar(boton)
        pass

    elif not panttxt.get():
        if num_g:
            signo = boton if boton != "=" else None
        else:
            pass

    elif panttxt.get():

        if boton == "=":
            numLabel.set("")
            calcular(signo, float(panttxt.get()), num_g)
            num_g = 0
            signo = ""

        else:
            calcular(signo, float(panttxt.get()), num_g)
            num_g = float(panttxt.get())
            signo = boton
            numLabel.set(f"{num_g} {signo}")
            eliminar(boton)

# Panel de botones
#-----------------------------------------------------------------------------#

botonsFrame = Frame(root)
botonsFrame.pack(side="bottom")

botones = [["7", "8", "9", "CA", "C"],
           ["4", "5", "6", "/", "*"],
           ["1", "2", "3", "-", "+"],
           ["0", ".", "="]]

# Creador de botones
def build_boton(boton, fila, columna):

    global botonsFrame

    if boton in "123456789.":
        b = Button(botonsFrame, width=10, height=5)
        b.config(text=boton, command= lambda: imprimir(boton))
        b.grid(row=fila, column=columna)

    elif boton == "0":
        b = Button(botonsFrame, width=10, height=5)
        b.config(text=boton, command= lambda: imprimir(boton))
        b.grid(row=fila, column=columna, columnspan=3, sticky="ew")

    else:
        b = Button(botonsFrame, width=10, height=5)
        b.config(text=boton, command= lambda: action(boton))
        b.grid(row=fila, column=columna)

# Bucle para la creación de botones
for fila, _ in enumerate(botones):

    for columna, boton in enumerate(botones[fila]):

        if boton == ".":
            build_boton(boton, fila, columna+2)

        elif boton == "=":
            build_boton(boton, fila, columna+2)

        else: 
            build_boton(boton, fila, columna)

root.mainloop()