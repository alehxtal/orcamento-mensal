import tkinter as tk

contas = [
    ("lan", "123"),
      ("ale", "456")
]

janela = tk.Tk()
janela.title("login")
janela.geometry("400x300")

tk.Label(janela, text="Usuario").pack()
usuario_entry = tk.Entry(janela)
usuario_entry.pack()

tk.Label(janela, text="Senha").pack()
senha_entry = tk.Entry(janela)
senha_entry.pack()

def verificador():
    usuario = usuario_entry.get()
    senha = senha_entry.get()
    if (usuario, senha) in contas:
        mensagem_label['text'] = "logado com sucesso"
    else:
        mensagem_label['text'] = "as informações estão erradas"

tk.Button(janela, text="login", command=verificador).pack()

mensagem_label = tk.Label(janela, text="")
mensagem_label.pack()

janela.mainloop()