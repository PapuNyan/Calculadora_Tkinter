##Se importa la biblioteca para la creacion de  la interfaz.
import tkinter as tk


root = tk.Tk()
root.title("Calculadora con Interfaz")
root.geometry("600x400")
entrada =  tk.Entry(root)
entrada.grid(row=0, column=0, columnspan=3, pady=15)


##Se inicia con el agregado de botones en la interfaz y sun funcionamiento.

def Ingresar_Numero(n):
    entrada.insert(tk.END, n)

botones= [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
contador = 0
for texto in botones:
    boton = tk.Button(root, text=texto, command=lambda w = texto: Ingresar_Numero(w), width=10, height=2)
    boton.grid(row=contador // 3+1 , column=contador % 3, padx=5, pady=5)
    contador += 1

##Se inicia con las operaciones para el funcionamiento.

def Calcular():
    try:
        expresion = entrada.get()

        if '+' in expresion:
            a, b = expresion.split('+')
            resultado = float(a) + float(b)

        elif '-' in expresion:
            a, b = expresion.split('-')
            resultado = float(a) - float(b)

        elif '*' in expresion:
            a, b = expresion.split('*')
            resultado = float(a) * float(b)

        elif '/' in expresion:
            a, b = expresion.split('/')
            if float(b) == 0:
                resultado = "Error"
            else:
                resultado = float(a) / float(b)

        else:
            resultado = "Inválido"

        entrada.delete(0, tk.END)
        entrada.insert(tk.END, resultado)

    except:
        entrada.delete(0, tk.END)
        entrada.insert(tk.END, "Error")

def Botones_Operaciones(n):
    entrada.insert(tk.END, n)

Operadores = ['+', '-', '*', '/']
contador = 10
for texto in Operadores:
    boton = tk.Button(root, text=texto, command=lambda x = texto: Botones_Operaciones(x), width=10, height=2)
    boton.grid(row=contador // 2+1, column=contador % 2, padx=5, pady=5)
    contador += 1

##No llevan sentencia for ya que no estamos recorriendo una lista, porque es un solo boton en cada funcion.

#def Calcular():
#    entrada.insert(tk.END, ????)

boton = tk.Button(root, text= '=', command= Calcular, width=10, height=2)
boton.grid(row=6, column=2, padx=5, pady=5)

def Borrar():
    entrada.delete(0, tk.END)

boton = tk.Button(root, text= 'C', command=Borrar, width=10, height=2)
boton.grid(row=7,column=2, padx=5, pady=5)


root.mainloop()