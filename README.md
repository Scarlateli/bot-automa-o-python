# 🤖 Bot RPA - Automação de Cadastro de Produtos

## 📋 Sobre

Sistema de automação RPA (Robotic Process Automation) desenvolvido em Python para cadastro automatizado de produtos em plataformas web. Reduz tempo de operação manual e minimiza erros humanos no processo de entrada de dados.

**Baseado em:** Curso Python Intensivão - [Hashtag Programação](https://www.hashtagtreinamentos.com/)  
**Desenvolvido por:** @scarlateli

---

## 🛠️ Stack Tecnológico

| Tecnologia | Função |
|------------|--------|
| **Python 3.x** | Linguagem base do projeto |
| **Pandas** | Processamento e manipulação de dados CSV |
| **PyAutoGUI** | Automação de interface gráfica (mouse/teclado) |
| **Subprocess** | Chamadas ao sistema operacional |
| **Git** | Controle de versão |
| **Warp Terminal** | Terminal moderno com IA integrada |

---

## ✨ Melhorias Implementadas

### Adaptações do código original:

#### 1. **Compatibilidade multiplataforma (macOS)**
- **Problema:** `pyautogui.hotkey("cmd", "space")` não funcionava com Raycast (alternativa ao Spotlight)
- **Solução:** Implementação de `subprocess.Popen()` para abertura direta do Chrome
- **Resultado:** Funciona independente do launcher do sistema (Spotlight/Raycast/Alfred)

```python
# Antes
pyautogui.hotkey("cmd", "space")
pyautogui.write("chrome")

# Depois
subprocess.Popen(["open", "-a", "Google Chrome", "url"])
```

#### 2. **Sincronização com eventos do navegador**
- Adição de `time.sleep(5)` estratégico após login
- Aguarda prompt de salvamento de senha do navegador
- Previne execução prematura do próximo passo

#### 3. **Validação de dados opcionais**
- Verificação `pd.isna()` antes de preencher campo "obs"
- Evita erros em campos vazios do CSV
- Garante robustez na leitura de dados

---

## 🔐 Considerações de Segurança

⚠️ **Atenção: Credenciais hardcoded**

As credenciais estão inseridas diretamente no código apenas para fins **didáticos**. Em ambiente de produção, **NUNCA** faça isso.

### Recomendação profissional:

```python
import os

# Carregar credenciais de variáveis de ambiente
email = os.getenv("BOT_EMAIL")
senha = os.getenv("BOT_PASSWORD")

pyautogui.write(email)
pyautogui.press("tab")
pyautogui.write(senha)
```

**Como configurar no terminal:**
```bash
export BOT_EMAIL="seu_email@exemplo.com"
export BOT_PASSWORD="sua_senha_segura"
```

Ou use um arquivo `.env` com `python-dotenv`:
```bash
pip install python-dotenv
```

```python
from dotenv import load_dotenv
import os

load_dotenv()
email = os.getenv("BOT_EMAIL")
senha = os.getenv("BOT_PASSWORD")
```

---

## 📦 Instalação

### Requisitos
- Python 3.8+
- macOS, Windows ou Linux
- Google Chrome instalado

### Setup

```bash
# 1. Clone o repositório
git clone <url-do-repo>
cd "python_auto_bot"

# 2. Crie ambiente virtual
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# ou
venv\Scripts\activate  # Windows

# 3. Instale dependências
pip install pandas pyautogui

# 4. Configure variáveis de ambiente (recomendado)
export BOT_EMAIL="seu_email@exemplo.com"
export BOT_PASSWORD="sua_senha"

# 5. Execute
python bot_jp.py
```

---

## 🎯 Uso

1. **Prepare os dados:** Garanta que `produtos.csv` está no diretório e/ou tenha sua propria base de dados
2. **Ajuste coordenadas:** Use `pegar_posicao.py` para capturar posições na sua tela (Selenium e prints também funcionam, até melhor para uso fora de sua máquina)
3. **Configure credenciais:** Defina variáveis de ambiente ou edite o código
4. **Execute:** `python bot_jp.py`

---

## ⚠️ Limitações Conhecidas

| Limitação | Impacto | Solução Futura |
|-----------|---------|----------------|
| Coordenadas hardcoded | Só funciona na resolução original | Detecção por imagem |
| Dependência de layout | Quebra se o site mudar | Migrar para Selenium |
| Sem tratamento de erros | Falhas silenciosas | Try-except e logs |
| Credenciais no código | Risco de segurança | Variáveis de ambiente |

---

## 🚀 Roadmap de Melhorias

### 1. Detecção visual de elementos
Substituir coordenadas fixas por reconhecimento de imagem:

```python
campo_email = pyautogui.locateOnScreen('assets/campo_email.png', confidence=0.8)
if campo_email:
    pyautogui.click(campo_email)
```

**Vantagens:**
- Funciona em qualquer resolução
- Mais robusto a mudanças de UI

### 2. Migração para Selenium WebDriver
Automação web nativa ao invés de simulação de mouse:

```python
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://exemplo.com/login")

driver.find_element(By.ID, "email").send_keys(email)
driver.find_element(By.ID, "password").send_keys(senha)
driver.find_element(By.ID, "btn-login").click()
```

**Benefícios:**
- Não depende de coordenadas
- Independente de resolução/monitor
- Mais rápido e confiável
- Padrão da indústria

### 3. Sistema de logging
```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info(f"Cadastrando produto {linha + 1}/{len(tabela)}")
```

### 4. Tratamento robusto de erros
```python
try:
    for linha in tabela.index:
        # automação
except Exception as e:
    logger.error(f"Erro no produto {linha}: {e}")
    continue  # Pula para o próximo produto
```

---

## 📂 Estrutura do Projeto

```
.
├── bot_jp.py           # Script principal de automação
├── pegar_posicao.py    # Utilitário para captura de coordenadas
├── produtos.csv        # Base de dados de produtos
├── venv/               # Ambiente virtual Python (não versionado)
└── README.md           # Esta documentação
```

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Siga o fluxo:

1. Fork o projeto
2. Crie uma branch: `git checkout -b feature/melhoria`
3. Commit suas mudanças: `git commit -m 'feat: adiciona X'`
4. Push: `git push origin feature/melhoria`
5. Abra um Pull Request

---

## 📝 Licença

Projeto educacional open-source. Livre para uso e modificação.

---

## 🙏 Créditos

- **Hashtag Programação** - Curso base e metodologia
- **Warp Terminal** - Ambiente de desenvolvimento
- **@scarlateli** - Implementação e adaptações

---

**Desenvolvido por @scarlateli**