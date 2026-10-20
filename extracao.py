import xml.etree.ElementTree as ET
from pathlib import Path


def _remover_namespaces(raiz):
    """Permite consultar XMLs com ou sem namespace da NF-e."""
    for elemento in raiz.iter():
        if "}" in elemento.tag:
            elemento.tag = elemento.tag.rsplit("}", 1)[1]


def _texto(elemento, caminho, padrao=""):
    if elemento is None:
        return padrao
    return elemento.findtext(caminho, default=padrao)


def extrair_nota(caminho_xml):
    """Extrai dados da nota e devolve uma linha CSV para cada produto."""
    caminho_xml = Path(caminho_xml)
    try:
        arvore = ET.parse(caminho_xml)
    except ET.ParseError as erro:
        raise ValueError(f"XML inválido ({erro})") from erro

    raiz = arvore.getroot()
    _remover_namespaces(raiz)

    destinatario = raiz.find(".//dest")
    total = raiz.find(".//total")
    dados_nota = {
        "arquivo_xml": caminho_xml.name,
        "numero_nf": _texto(raiz, ".//ide/nNF"),
        "data_emissao": _texto(raiz, ".//ide/dhEmi"),
        "emitente": _texto(raiz, ".//emit/xNome"),
        "cnpj_emitente": _texto(raiz, ".//emit/CNPJ"),
        "destinatario": _texto(destinatario, "xNome"),
        "cpf_destinatario": _texto(destinatario, "CPF"),
        "cnpj_destinatario": _texto(destinatario, "CNPJ"),
        "valor_total_nf": _texto(total, "vNF"),
        "icms_total_nf": _texto(total, "vICMS"),
    }

    linhas = []
    for detalhe in raiz.findall(".//det"):
        produto = detalhe.find("prod")
        if produto is None:
            continue

        # O grupo de ICMS varia conforme o CST/CSOSN. Procuramos os campos
        # dentro do grupo ICMS encontrado para este item.
        grupo_icms = detalhe.find("imposto/ICMS")
        if grupo_icms is None or len(grupo_icms) == 0:
            grupo_icms = None
        else:
            grupo_icms = grupo_icms[0]

        linha = {
            **dados_nota,
            "codigo_produto": _texto(produto, "cProd"),
            "produto": _texto(produto, "xProd"),
            "quantidade": _texto(produto, "qCom"),
            "valor_produto": _texto(produto, "vProd"),
            "valor_icms": _texto(grupo_icms, "vICMS"),
            "aliquota_icms": _texto(grupo_icms, "pICMS"),
        }
        linhas.append(linha)

    return linhas
