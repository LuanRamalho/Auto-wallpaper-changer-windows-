import ctypes, os, random

# Solicita ao usuário o caminho da pasta onde estão as imagens
folder = input("Wallpaper folder: ")

# Cria uma lista de arquivos de imagem (terminados em .jpg ou .png) na pasta
files = [f for f in os.listdir(folder) if f.endswith((".jpg", ".png"))]

# Escolhe aleatoriamente um arquivo da lista
wall = random.choice(files)

# Cria o caminho absoluto completo para a imagem escolhida
path = os.path.abspath(folder + "/" + wall)

# Define a imagem escolhida como o novo papel de parede do Windows
# A função SetParametersInfoW é usada para alterar as configurações do sistema
ctypes.windll.user32.SystemParametersInfoW(20, 0, path, 3)

# Imprime o caminho do novo papel de parede definido
print("Wallpaper changed to:", wall)

input()