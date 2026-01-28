import os

def abrir_pdf_para_impressao(caminho_pdf):
    """
    Abre o PDF no visualizador padrão do Windows para que o usuário imprima manualmente.
    """
    try:
        if os.name == "nt":
            os.startfile(caminho_pdf)  # abre no visualizador padrão
        else:
            os.system(f"xdg-open '{caminho_pdf}'")  # Linux
        return True
    except Exception as e:
        print(f"Erro ao abrir PDF: {e}")
        return False
