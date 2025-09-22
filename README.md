# 🤖 Automação de Cadastro de Produtos com Python

Este projeto automatiza o cadastro de produtos em um sistema web utilizando **PyAutoGUI** e **Pandas**.  
A base de dados utilizada é um arquivo CSV.

---

## 🚀 Funcionalidades

- Acesso automático ao sistema web
- Login automatizado
- Leitura de produtos a partir de `produtos.csv`
- Cadastro automatizado dos produtos

---

## 📂 Estrutura

- `codigo.py` — Script principal da automação
- `auxiliar.py` — Captura de posições do mouse para automação
- `produtos.csv` — Base de dados dos produtos

---

## ⚙️ Como executar

1. Clone o repositório:
   ```bash
   git clone https://github.com/seu-usuario/projeto-automacao.git
   cd projeto-automacao
   ```
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Execute o script principal:
   ```bash
   python codigo.py
   ```

---

## 🛠️ Tecnologias

- Python
- PyAutoGUI
- Pandas

---

## 📌 Observações

- O script utiliza coordenadas fixas de tela (`pyautogui.click(x, y)`), que podem variar conforme o monitor.
- Use `auxiliar.py` para capturar novas posições do mouse, se necessário.
- Projeto com fins educacionais.

---

## 👨‍💻 Autor

Feito por **Pietro Henrique Gomes de Andrade**  
📧 Email: hpietro540@gmail.com 
💼 [LinkedIn](https://www.linkedin.com/in/pietro-andrade-a6061a386)  
🐙 [GitHub](https://github.com/PietroHenriqueAndrade)