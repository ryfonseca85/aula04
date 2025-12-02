import tkinter as tk
from tkinter import messagebox


# ----- Funções -----

def par_ou_impar():
    try:
        num = int(entry1.get())
        if num % 2 == 0:
            messagebox.showinfo("Resultado", f"{num} é PAR.")
        else:
            messagebox.showinfo("Resultado", f"{num} é ÍMPAR.")
    except ValueError:
        messagebox.showerror("Erro", "Digite um número válido!")


def comparar_numeros():
    try:
        numero1 = int(entry1.get())
        numero2 = int(entry2.get())

        if numero1 > numero2:
            messagebox.showinfo("Resultado", f"{numero1} é maior que {numero2}.")
        elif numero1 < numero2:
            messagebox.showinfo("Resultado", f"{numero2} é maior que {numero1}.")
        else:
            messagebox.showinfo("Resultado", "Os números são iguais.")
    except ValueError:
        messagebox.showerror("Erro", "Digite dois números válidos!")


def dobro():
    try:
        valor = int(entry1.get())
        resultado = valor * 2
        messagebox.showinfo("Resultado", f"O dobro de {valor} é {resultado}.")
    except ValueError:
        messagebox.showerror("Erro", "Digite um número válido!")


# ----- Janela Principal -----

janela = tk.Tk()
janela.title("Menu de Operações")
janela.geometry("320x300")


# ----- Labels -----

label_instrucao = tk.Label(janela, text="Digite os valores abaixo:")
label_instrucao.pack(pady=5)

label1 = tk.Label(janela, text="Número 1:")
label1.pack()
entry1 = tk.Entry(janela)
entry1.pack()

label2 = tk.Label(janela, text="Número 2 (se necessário):")
label2.pack()
entry2 = tk.Entry(janela)
entry2.pack()


# ----- Botões -----

btn1 = tk.Button(janela, text="Par ou Ímpar", width=20, command=par_ou_impar)
btn1.pack(pady=5)

btn2 = tk.Button(janela, text="Comparar Números", width=20, command=comparar_numeros)
btn2.pack(pady=5)

btn3 = tk.Button(janela, text="Dobro", width=20, command=dobro)
btn3.pack(pady=5)


# ----- Iniciar Interface -----
janela.mainloop()
