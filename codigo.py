import pyautogui
import time
import pandas as pd

# Configuração de pausa entre comandos
pyautogui.PAUSE = 0.3

# --- Passo 1: Abrir navegador e acessar o sistema ---
pyautogui.press("win")
pyautogui.write("Edge")
pyautogui.press("enter")
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
time.sleep(3)

# --- Passo 2: Login ---
pyautogui.click(x=472, y=355)  # Campo de email
pyautogui.write("pietroDev2024@gmail.com")
pyautogui.press("tab")         # Campo de senha
pyautogui.write("2832783")
pyautogui.press("enter")       # Botão de login
time.sleep(3)

# --- Passo 3: Importar base de produtos ---
tabela = pd.read_csv("produtos.csv")
print(tabela)

# --- Passo 4: Cadastro automatizado dos produtos ---
for linha in tabela.index:
    pyautogui.click(x=472, y=238)  # Campo código
    pyautogui.write(str(tabela.loc[linha, "codigo"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "marca"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")
    obs = tabela.loc[linha, "obs"]
    if not pd.isna(obs):
        pyautogui.write(str(obs))
    pyautogui.press("tab")
    pyautogui.press("enter")  # Botão enviar/cadastrar
    pyautogui.scroll(5000)    # Scroll para topo

# Fim do processo
