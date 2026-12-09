import tkinter as tk
from tkinter import messagebox
import math
def sumar():
    numero1=float(caja_num1.get())
    numero2=float(caja_num2.get())
    resultado=numero1+numero2
    messagebox.showinfo("SUMA", f"Resultado: {resultado}")
def restar():
    numero1=float(caja_num1.get())
    numero2=float(caja_num2.get())
    resultado=numero1-numero2
    messagebox.showinfo("RESTA", f"Resultado: {resultado}")
def multiplicar():
    numero1=float(caja_num1.get())
    numero2=float(caja_num2.get())
    resultado=numero1*numero2
    messagebox.showinfo("MULTIPLICAR", f"Resultado: {resultado}")
def dividir():
    numero1=float(caja_num1.get())
    numero2=float(caja_num2.get())
    resultado=numero1/numero2
    messagebox.showinfo("DIVIDIR", f"Resultado: {resultado}")
def raizCuadrada():
    numero1=float(caja_num1.get())
    resultado=math.sqrt(numero1)
    messagebox.showinfo("RAÍZ CUADRADA", f"Resultado: {resultado}")
def potencia():
    numero1=float(caja_num1.get())
    numero2=float(caja_num2.get())
    resultado=math.pow(numero1, numero2)
    messagebox.showinfo("POTENCIA", f"Resultado: {resultado}")


#Crear ventana 
ventana=tk.Tk()
ventana.title("CALCULADORA")
etiqueta=tk.Label(ventana, text="Número 1")
etiqueta.grid(row=0, column=0, padx=5, pady=2)
etiqueta=tk.Label(ventana, text="Número 2")
etiqueta.grid(row=0, column=1, padx=5, pady=2)

#Crear entradas de texto
caja_num1=tk.Entry(ventana, width=20)
caja_num1.grid(row=1, column=0, padx=10, pady=10)
caja_num2=tk.Entry(ventana, width=20)
caja_num2.grid(row=1, column=1, padx=10, pady=10)

#Crear botones de operaciones
boton_sumar=tk.Button(ventana, text="Sumar", width=10, command=sumar)
boton_sumar.grid(row=2, column=0, padx=5, pady=5)
boton_restar=tk.Button(ventana, text="Restar", width=10, command=restar)
boton_restar.grid(row=2, column=1, padx=5, pady=5)
boton_multiplicar=tk.Button(ventana, text="Multiplicar", width=10, command=multiplicar)
boton_multiplicar.grid(row=3, column=0, padx=5, pady=5)
boton_dividir=tk.Button(ventana, text="Dividir", width=10, command=dividir)
boton_dividir.grid(row=3, column=1, padx=5, pady=5)
boton_raizCuadrada=tk.Button(ventana, text="Raíz Cuadrada", width=10, command=raizCuadrada)
boton_raizCuadrada.grid(row=4, column=0, padx=5, pady=5)
boton_potencia=tk.Button(ventana, text="Potencia", width=10, command=potencia)
boton_potencia.grid(row=4, column=1, padx=5, pady=5)

#Iniciar la interfaz gráfica
ventana.mainloop()