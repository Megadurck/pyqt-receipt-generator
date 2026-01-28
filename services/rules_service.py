from config import (
    TIPO_ECV,
    TIPO_CAUTELAR,
    TIPO_TROCO,
    VALOR_ECV
)
import re

def calcular_valor(tipo_vistoria, valor_informado=None):
    if tipo_vistoria == TIPO_ECV:
        return VALOR_ECV

    if tipo_vistoria == TIPO_CAUTELAR:
        if valor_informado is None:
            raise ValueError("Cautelar exige valor informado")
        return float(valor_informado)

    if tipo_vistoria == TIPO_TROCO:
        return float(valor_informado or 0)

    raise ValueError("Tipo de vistoria inválido")

def obter_mascara_placa(tipo_placa):
    """
    Retorna a máscara para o QLineEdit de acordo com o tipo de placa.
    """
    if tipo_placa.lower() == "mercosul":
        return "AAA-9A99;_"
    else:  # Normal
        return "AAA-9999;_"


def validar_placa(placa, tipo_placa):
    """
    Valida se a placa corresponde ao tipo escolhido.
    """
    placa = placa.upper()
    if tipo_placa.lower() == "mercosul":
        padrao = r"^[A-Z]{3}-\d[A-Z]\d{2}$"
    else:  # Normal
        padrao = r"^[A-Z]{3}-\d{4}$"

    if not re.match(padrao, placa):
        raise ValueError(f"Placa inválida para o tipo {tipo_placa}")
    return True

