import pyautogui
import pandas as pd
import time 

#importar a base de produtos pra cadastrar
tabela = pd.read_csv("produtos.csv")
print(tabela)

# define o tempo de espera entre os comandos do pyautogui
pyautogui.PAUSE = 0.5   

# abrir o navegador (chrome) --- aqui tive que mudar, ao inves de usar os comandos do pyautogui, usei subprocess.popen pois com o comando .hotkey cmd+enter nao funcionava devido ao app raycast que substitui o spotlight do mac
#•  subprocess: Biblioteca Python que executa comandos do sistema operacional
#•  Popen: Abre um processo (programa) no sistema
#•  "open": Comando do macOS para abrir aplicativos
#•  "-a": Flag que significa "application" (aplicativo)
import subprocess
subprocess.Popen(["open", "-a", "Google Chrome", "https://dlp.hashtagtreinamentos.com/python/intensivao/login"])

# esperar o tempo de carregar
time.sleep(5)

#fazer o login no site/sistema

pyautogui.click(x=615, y=449)
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab")
pyautogui.write("sua senha")
pyautogui.click(x=639, y=555)
pyautogui.press("enter")

time.sleep(5) # deixei esse tempo pois estava dando aviso de senha no navegador

#percorrer linha a linha do site, olhando para o arquivo csv ---- lembrando que esses comandos foram criados para este site de exemplo do curso, caso for utilizar, substituir por compos de seu arquivo csv e site
for linha in tabela.index:
    # clicar no campo de código
    pyautogui.click(x=586, y=334)
    # pegar da tabela o valor do campo que a gente quer preencher
    codigo = tabela.loc[linha, "codigo"]
    # preencher o campo
    pyautogui.write(str(codigo))
    # passar para o proximo campo
    pyautogui.press("tab")
    # preencher o campo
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
        pyautogui.write(str(tabela.loc[linha, "obs"]))
    pyautogui.press("tab")
    pyautogui.press("enter") # cadastra o produto (botao enviar)    














