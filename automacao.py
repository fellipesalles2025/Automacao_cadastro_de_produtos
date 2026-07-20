import pyautogui
import time
import pandas as pd

#pyautogui.hotkey -> atalho
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
tabela = pd.read_csv("produtos.csv")
pyautogui.PAUSE = 1

pyautogui.press("win")
pyautogui.write("brave")
pyautogui.press("enter")
time.sleep(3)
pyautogui.hotkey('ctrl', 't')
pyautogui.write(link)
pyautogui.press("enter")
time.sleep(3)
pyautogui.press("tab")
pyautogui.write("email@email.com")
pyautogui.press("tab")
pyautogui.write("fsalles@189")
pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(3)
for linha in tabela.index:
    pyautogui.click(x=694, y=356)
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
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab")
    pyautogui.press("enter")
    pyautogui.press("pgup")
