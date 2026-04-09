import tkinter as tk
from tkinter import messagebox
import backend

BG_COLOR = "#1e1e1e"
FRAME_BG = "#252526"
TEXT_FG = "#d4d4d4"
INPUT_BG = "#3c3c3c"
INPUT_FG = "#ffffff"
CURSOR_COLOR = "#ffffff"
BTN_ENCRYPT = "#2e7d32"
BTN_DECRYPT = "#c62828"
BTN_FG = "#ffffff"

LISTA_CIFRAS = [
    "Cifra de César",
    "Substituição Monoalfabética"
]

def processar_texto(mode):
    text = text_input.get("1.0", tk.END).strip()
    key = entry_key.get().strip()
    cipher_type = cipher_var.get()
    
    if not text:
        messagebox.showwarning("Aviso", "insira texto.")
        return
    if not key:
        messagebox.showwarning("Aviso", "insira chave.")
        return
        
    try:
        resultado = backend.processar_cifra(cipher_type, text, key, mode=mode)
        text_output.delete("1.0", tk.END)
        text_output.insert(tk.END, resultado)
    except ValueError as e:
        messagebox.showerror("Erro de Chave", str(e))
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro inesperado:\n{str(e)}")

def preencher_chave_aleatoria():
    nova_chave = backend.gerar_chave_mono()
    entry_key.delete(0, tk.END)
    entry_key.insert(0, nova_chave)

def atualizar_interface(*args):
    """Muda o texto da chave e mostra/esconde o botão de gerar dependendo da cifra"""
    cifra_atual = cipher_var.get()
    entry_key.delete(0, tk.END)
    
    if cifra_atual == "Substituição Monoalfabética":
        lbl_key.config(text="3. chave (26 Letras):")
        btn_random.pack(side="left", padx=5)
    else:
        lbl_key.config(text="3. chave (Número):")
        btn_random.pack_forget()

root = tk.Tk()
root.title("criptografia")
root.geometry("550x600")
root.configure(padx=20, pady=20, bg=BG_COLOR)

lbl_title = tk.Label(root, text="criptografia", font=("Helvetica", 16, "bold"), bg=BG_COLOR, fg=TEXT_FG)
lbl_title.pack(pady=(0, 15))

frame_method = tk.LabelFrame(root, text=" 1. Cifra ", font=("Helvetica", 10, "bold"), bg=BG_COLOR, fg=TEXT_FG, padx=10, pady=10)
frame_method.pack(fill="x", pady=5)

cipher_var = tk.StringVar(value=LISTA_CIFRAS[0])
cipher_var.trace_add("write", atualizar_interface)

dropdown_cifras = tk.OptionMenu(frame_method, cipher_var, *LISTA_CIFRAS)
dropdown_cifras.config(bg=INPUT_BG, fg=INPUT_FG, activebackground=BG_COLOR, activeforeground=INPUT_FG, highlightthickness=0, font=("Helvetica", 10))
dropdown_cifras["menu"].config(bg=INPUT_BG, fg=INPUT_FG, font=("Helvetica", 10))
dropdown_cifras.pack(fill="x", padx=5)

frame_input = tk.LabelFrame(root, text=" 2. texto ", font=("Helvetica", 10, "bold"), bg=BG_COLOR, fg=TEXT_FG, padx=10, pady=10)
frame_input.pack(fill="x", pady=5)
text_input = tk.Text(frame_input, height=5, width=50, bg=INPUT_BG, fg=INPUT_FG, insertbackground=CURSOR_COLOR, relief="flat", font=("Consolas", 10))
text_input.pack(fill="x")

frame_key = tk.Frame(root, bg=BG_COLOR)
frame_key.pack(fill="x", pady=15)
lbl_key = tk.Label(frame_key, text="3. chave (Número):", font=("Helvetica", 10, "bold"), bg=BG_COLOR, fg=TEXT_FG)
lbl_key.pack(side="left")
entry_key = tk.Entry(frame_key, width=28, bg=INPUT_BG, fg=INPUT_FG, insertbackground=CURSOR_COLOR, relief="flat", font=("Consolas", 10))
entry_key.pack(side="left", padx=10)
btn_random = tk.Button(frame_key, text="🎲 Gerar", bg="#555555", fg=BTN_FG, relief="flat", font=("Helvetica", 9), command=preencher_chave_aleatoria)

frame_buttons = tk.Frame(root, bg=BG_COLOR)
frame_buttons.pack(pady=10)

btn_encrypt = tk.Button(frame_buttons, text="criptografar", bg=BTN_ENCRYPT, fg=BTN_FG, activebackground="#1b5e20", activeforeground=BTN_FG, font=("Helvetica", 11, "bold"), relief="flat", padx=15, pady=5, command=lambda: processar_texto("encrypt"))
btn_encrypt.pack(side="left", padx=10)

btn_decrypt = tk.Button(frame_buttons, text="descriptografar", bg=BTN_DECRYPT, fg=BTN_FG, activebackground="#b71c1c", activeforeground=BTN_FG, font=("Helvetica", 11, "bold"), relief="flat", padx=15, pady=5, command=lambda: processar_texto("decrypt"))
btn_decrypt.pack(side="right", padx=10)

frame_output = tk.LabelFrame(root, text=" resultado ", font=("Helvetica", 10, "bold"), bg=BG_COLOR, fg=TEXT_FG, padx=10, pady=10)
frame_output.pack(fill="x", pady=15)
text_output = tk.Text(frame_output, height=6, width=50, bg=INPUT_BG, fg=INPUT_FG, insertbackground=CURSOR_COLOR, relief="flat", font=("Consolas", 10))
text_output.pack(fill="x")

atualizar_interface()

root.mainloop()