import pyautogui
import time

def capturar_posicao_mouse(delay=5):
    """
    Aguarda alguns segundos e exibe a posição atual do mouse.
    """
    print(f"Aguardando {delay} segundos para capturar a posição do mouse...")
    time.sleep(delay)
    posicao = pyautogui.position()
    print(f"Posição do mouse: {posicao}")

if __name__ == "__main__":
    capturar_posicao_mouse()