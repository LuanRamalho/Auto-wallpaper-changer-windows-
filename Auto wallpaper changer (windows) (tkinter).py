import customtkinter as ctk
import ctypes
import os
import random
from tkinter import filedialog, messagebox

# --- Função Principal para Mudar o Papel de Parede ---
def change_wallpaper(folder_path):
    """Seleciona uma imagem aleatória e a define como papel de parede do Windows."""
    try:
        # Filtra arquivos de imagem
        files = [f for f in os.listdir(folder_path) if f.endswith((".jpg", ".png", ".jpeg"))]

        if not files:
            messagebox.showerror("Erro", "Nenhuma imagem (.jpg, .png, .jpeg) encontrada na pasta!")
            return

        # Escolhe aleatoriamente um arquivo
        wall = random.choice(files)
        
        # Cria o caminho absoluto
        path = os.path.abspath(os.path.join(folder_path, wall))

        # Define o papel de parede usando a API do Windows
        # SPI_SETDESKWALLPAPER = 20
        # SPIF_UPDATEINIFILE | SPIF_SENDCHANGE = 3
        ctypes.windll.user32.SystemParametersInfoW(20, 0, path, 3)

        # Atualiza o rótulo de status
        status_label.configure(text=f"Papel de parede alterado para:\n**{wall}**", text_color="green")
        
    except FileNotFoundError:
        messagebox.showerror("Erro", "A pasta especificada não foi encontrada. Verifique o caminho.")
        status_label.configure(text="Status: Erro de caminho", text_color="red")
    except Exception as e:
        messagebox.showerror("Erro Inesperado", f"Ocorreu um erro: {e}")
        status_label.configure(text="Status: Erro", text_color="red")


# --- Funções da Interface Gráfica ---

def select_folder():
    """Abre uma caixa de diálogo para selecionar a pasta das imagens."""
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        folder_entry.delete(0, ctk.END)
        folder_entry.insert(0, folder_selected)
        status_label.configure(text="Pasta selecionada. Clique em 'Mudar Agora'.", text_color="blue")

def handle_change():
    """Inicia o processo de mudança do papel de parede."""
    folder_path = folder_entry.get()
    if folder_path:
        change_wallpaper(folder_path)
    else:
        messagebox.showwarning("Aviso", "Por favor, selecione ou digite o caminho da pasta.")
        status_label.configure(text="Status: Aguardando pasta...", text_color="orange")


# --- Configuração da Janela Principal (GUI) ---

# Configurações iniciais do CustomTkinter
ctk.set_appearance_mode("System")  # Padrão: "Light", "Dark", "System"
ctk.set_default_color_theme("blue") # Temas: "blue", "dark-blue", "green"

# Cria a janela principal
app = ctk.CTk()
app.title("🎨 Auto Wallpaper Changer (Windows)")
app.geometry("500x380")

# --- Componentes da Interface ---

# Título
title_label = ctk.CTkLabel(
    app, 
    text="🖼️ Trocador Automático de Papel de Parede",
    font=ctk.CTkFont(size=20, weight="bold"),
    text_color="#FF4500" # Laranja escuro vibrante
)
title_label.pack(pady=20, padx=20)

# Frame para o campo de entrada e botão de seleção
input_frame = ctk.CTkFrame(app)
input_frame.pack(pady=10, padx=20, fill="x")

# Campo de entrada (Entry) para o caminho da pasta
folder_entry = ctk.CTkEntry(
    input_frame, 
    placeholder_text="Digite ou selecione o caminho da pasta de wallpapers...",
    width=300
)
folder_entry.pack(side="left", padx=(15, 5), pady=15, expand=True, fill="x")

# Botão para selecionar a pasta (Browse)
browse_button = ctk.CTkButton(
    input_frame, 
    text="🔍 Selecionar Pasta", 
    command=select_folder,
    fg_color="#4682B4", # Azul aço
    hover_color="#5F9EA0"
)
browse_button.pack(side="right", padx=(5, 15), pady=15)

# Botão principal para mudar o papel de parede
change_button = ctk.CTkButton(
    app, 
    text="✨ MUDAR AGORA (Random)", 
    command=handle_change,
    font=ctk.CTkFont(size=16, weight="bold"),
    height=40,
    fg_color="#8A2BE2", # Azul violeta
    hover_color="#9370DB"
)
change_button.pack(pady=20, padx=20, fill="x")

# Rótulo de status/feedback
status_label = ctk.CTkLabel(
    app, 
    text="Status: Aguardando seleção da pasta...",
    text_color="gray",
    font=ctk.CTkFont(size=14)
)
status_label.pack(pady=(10, 20), padx=20)

# Inicia o loop principal da interface
app.mainloop()