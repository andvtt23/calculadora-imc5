import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

def calcular_imc():
    try:
        altura = float(entry_altura.get())
        peso = float(entry_peso.get())

        if altura <= 0 or peso <= 0:
            messagebox.showerror("Erro", "Altura e peso devem ser valores positivos.")
            return

        imc = peso / (altura ** 2)

        if imc < 18.5:
            status = "Abaixo do peso"
        elif 18.5 <= imc < 25:
            status = "Peso normal"
        elif 25 <= imc < 30:
            status = "Sobrepeso"
        elif 30 <= imc < 35:
            status = "Obesidade grau 1"
        elif 35 <= imc < 40:
            status = "Obesidade grau 2"
        else:
            status = "Obesidade grau 3"

        label_resultado["text"] = f"Seu IMC: {imc:.2f}\nStatus: {status}"

    except ValueError:
        messagebox.showerror("Erro", "Por favor, insira valores numéricos válidos.")

janela = tk.Tk()
janela.title("Calculadora de IMC")

label_altura = ttk.Label(janela, text="Altura (metros):")
label_altura.grid(column=0, row=0, padx=10, pady=5)
entry_altura = ttk.Entry(janela)
entry_altura.grid(column=1, row=0, padx=10, pady=5)



label_peso = ttk.Label(janela, text="Peso (quilogramas):")
label_peso.grid(column=0, row=1, padx=10, pady=5)
entry_peso = ttk.Entry(janela)
entry_peso.grid(column=1, row=1, padx=10, pady=5)

botao_calcular = ttk.Button(janela, text="Calcular IMC", command=calcular_imc)
botao_calcular.grid(column=0, row=2, columnspan=2, padx=10, pady=10)

label_resultado = ttk.Label(janela, text="")
label_resultado.grid(column=0, row=3, columnspan=2, padx=10, pady=5)

janela.mainloop()