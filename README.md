# pyqt-receipt-generator
Aplicativo desktop em Python (PyQt6) para geração de recibos de vistoria veicular em PDF.

# 🧾 Gerador de Recibos em PDF – PyQt6

Aplicação desktop desenvolvida em **Python + PyQt6** para geração rápida de recibos em PDF para serviços de vistoria veicular.  
O sistema funciona de forma **local**, sem necessidade de banco de dados, salvando um histórico simples em **JSON**.

Projeto focado em **praticidade, portabilidade e uso real em ambiente empresarial**.

---

## 🚀 Funcionalidades

✔ Geração de recibo em PDF  
✔ Interface gráfica intuitiva  
✔ Máscara automática para placa (Normal / Mercosul)  
✔ Valor automático para vistoria ECV  
✔ Salvamento de histórico local em JSON  
✔ Abertura automática do PDF após gerar  
✔ Executável para Windows (sem necessidade de instalar Python)

---

## 🖥️ Tecnologias Utilizadas

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![PyQt6](https://img.shields.io/badge/PyQt6-GUI-green?logo=qt&logoColor=white)
![ReportLab](https://img.shields.io/badge/ReportLab-PDF-red)
![JSON](https://img.shields.io/badge/JSON-Storage-black?logo=json&logoColor=white)
![PyInstaller](https://img.shields.io/badge/PyInstaller-Executable-orange)


> 🔹 Abordagem moderna **local-first app**: simples, rápida e sem dependência de servidor ou banco de dados.

---

## 📂 Estrutura do Projeto

```
recibo_vistoria/
│
├── assets/                 # Logo e template do PDF
├── data/                   # Histórico salvo em JSON
├── services/
│   ├── pdf_service.py      # Geração do PDF
│   ├── rules_service.py    # Regras de negócio
│   └── storage_service.py  # Salvamento em JSON
│
├── utils/
│   └── path_utils.py       # Caminhos compatíveis com executável
│
├── main_window.py          # Interface principal
├── main.py                 # Inicialização do app
└── requirements.txt
```

---

## ▶️ Como Executar o Projeto (Modo Dev)

```bash
# Criar ambiente virtual
python -m venv venv

# Ativar
venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt

# Rodar o sistema
python main.py
```

---

## 📦 Gerar Executável (Windows)

```bash
pyinstaller --noconfirm --onefile --windowed ^
--add-data "assets;assets" ^
--add-data "data;data" ^
main.py
```

O executável será criado em:

```
dist/main.exe
```

---

## 🧠 Aprendizados Envolvidos

Este projeto envolve conceitos importantes de desenvolvimento:

- Estruturação de aplicações desktop  
- Separação de responsabilidades (UI, regras, serviços)  
- Geração dinâmica de PDFs  
- Empacotamento de aplicações Python  
- Persistência de dados sem banco (JSON)  
- Preparação de software para uso real em empresa  

---

## 📌 Observação

O template de recibo foi mantido **genérico** para preservar dados sensíveis.  
A logo presente na interface é usada apenas para fins demonstrativos do projeto.

