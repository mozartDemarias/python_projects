import tkinter as tk
from tkinter import messagebox, simpledialog

def calcular_media():
    try:
       
        n1 = float(entry_n1.get())
        n2 = float(entry_n2.get()) 
        
        media_ponderada = ((n1 * 2) + (n2 * 3)) / 5

        if media_ponderada >= 7:
            messagebox.showinfo("Resultado", f"Média: {media_ponderada:.2f}\nAprovado!")
        
        elif media_ponderada >= 5:
           
            nota_recup = simpledialog.askfloat("Recuperação", "Digite a nota da recuperação:")
            
            if nota_recup is not None:
                media_final = (media_ponderada + nota_recup) / 2
                if media_final >= 5:
                    messagebox.showinfo("Resultado", f"Média Final: {media_final:.2f}\nAprovado na recuperação!")
                else:
                    messagebox.showinfo("Resultado", f"Média Final: {media_final:.2f}\nReprovado na recuperação.")
        else:
            messagebox.showinfo("Resultado", f"Média: {media_ponderada:.2f}\nReprovado.")
            
    except ValueError:
        messagebox.showerror("Erro", "Por favor, insira valores numéricos válidos.")


janela = tk.Tk()
janela.title("Cálculo de Média")
janela.geometry("300x250")


tk.Label(janela, text="Nota 1 (Peso 2):").pack(pady=5)
entry_n1 = tk.Entry(janela)
entry_n1.pack()

tk.Label(janela, text="Nota 2 (Peso 3):").pack(pady=5)
entry_n2 = tk.Entry(janela)
entry_n2.pack()

btn_calcular = tk.Button(janela, text="Calcular", command=calcular_media)
btn_calcular.pack(pady=20)

janela.mainloop()