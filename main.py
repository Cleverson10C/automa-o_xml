import csv
from pathlib import Path
from extracao import extrair_nota

def salvar_csv(linhas, caminho_csv):
    """Grava um relatório em blocos: identificação, resumo e itens por nota."""
    def numero_br(valor, moeda=False, percentual=False):
        if not valor:
            return ""
        try:
            numero = float(valor)
        except (TypeError, ValueError):
            return valor
        formatado = f"{numero:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        if moeda:
            return f"R$ {formatado}"
        if percentual:
            return f"{formatado}%"
        return formatado

    with caminho_csv.open("w", newline="", encoding="utf-8-sig") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        arquivos = dict.fromkeys(linha["arquivo_xml"] for linha in linhas)

        for nome_arquivo in arquivos:
            itens = [linha for linha in linhas if linha["arquivo_xml"] == nome_arquivo]
            nota = itens[0]

            escritor.writerow(["Arquivo de origem:", f"{nome_arquivo}; {nota['numero_nf']}"])
            escritor.writerow(["Data de emissão:", nota["data_emissao"]])
            escritor.writerow(["Emitente:", nota["emitente"]])
            escritor.writerow(["CNPJ do emitente:", nota["cnpj_emitente"]])
            escritor.writerow(["Destinatário:", nota["destinatario"]])
            if nota["cpf_destinatario"]:
                escritor.writerow(["CPF do destinatário:", nota["cpf_destinatario"]])
            if nota["cnpj_destinatario"]:
                escritor.writerow(["CNPJ do destinatário:", nota["cnpj_destinatario"]])
            escritor.writerow(["Total da nota:", numero_br(nota["valor_total_nf"], moeda=True)])
            escritor.writerow(["ICMS total da nota:", numero_br(nota["icms_total_nf"], moeda=True)])
            escritor.writerow([])

            escritor.writerow(["Produtos da nota"])
            escritor.writerow([
                "Código",
                "Descrição",
                "Quantidade",
                "Valor do produto",
                "ICMS do produto",
                "Alíquota ICMS",
            ])
            for item in itens:
                escritor.writerow([
                    item["codigo_produto"],
                    item["produto"],
                    numero_br(item["quantidade"]),
                    numero_br(item["valor_produto"], moeda=True),
                    numero_br(item["valor_icms"], moeda=True),
                    numero_br(item["aliquota_icms"], percentual=True),
                ])
            escritor.writerow([])


def main():
    pasta = Path(__file__).resolve().parent
    arquivos_xml = [pasta / "nfe.xml", pasta / "nfe2.xml"]
    linhas_csv = []

    for caminho_xml in arquivos_xml:
        if not caminho_xml.exists():
            print(f"Arquivo não encontrado: {caminho_xml.name}")
            continue

        try:
            linhas_csv.extend(extrair_nota(caminho_xml))
        except (OSError, ValueError) as erro:
            print(f"Não foi possível processar {caminho_xml.name}: {erro}")

    caminho_csv = pasta / "nfe_detalhes.csv"
    salvar_csv(linhas_csv, caminho_csv)
    print(f"CSV gerado: {caminho_csv}")
    print(f"Notas processadas: {len({linha['arquivo_xml'] for linha in linhas_csv})}")
    print(f"Itens exportados: {len(linhas_csv)}")


if __name__ == "__main__":
    main()

