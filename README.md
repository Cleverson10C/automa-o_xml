# 🧾 Automação de Leitura de NF-e

<p align="center">
  <a href="docs/images/nfe-automacao.webp"><img src="docs/images/nfe-automacao.webp" alt="Dois arquivos XML de notas fiscais convertidos em um único relatório CSV" width="47%"></a>
  <a href="docs/images/nfe-relatorio.webp"><img src="docs/images/nfe-relatorio.webp" alt="Relatório com o total de uma nota de exemplo e uma tabela dos produtos extraídos" width="47%"></a>
</p>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![XML](https://img.shields.io/badge/XML-527866?style=for-the-badge)
![CSV](https://img.shields.io/badge/CSV-527866?style=for-the-badge)

## 📋 Sobre o projeto

A **Automação de Leitura de NF-e** reúne dados de notas fiscais eletrônicas em um CSV para facilitar a conferência de compras e a consulta dos produtos registrados.

### Como funciona na prática

1. O script lê os arquivos XML indicados e extrai dados de emissão, emitente, destinatário, valores, ICMS e informações de cada item.
2. O relatório agrupa os produtos pela nota de origem e formata os valores no padrão brasileiro. Se um XML estiver ausente ou ilegível, o script informa a ocorrência e continua com os outros arquivos.

### Como o projeto é construído

A implementação separa a leitura do XML da exportação do CSV. O relatório pode ser aberto em uma planilha para conferência.

## ✨ O que é extraído

Para cada nota, o programa coleta número e data de emissão, emitente e CNPJ, destinatário e CPF ou CNPJ quando disponíveis, valor total e ICMS total. Para cada produto, coleta código, descrição, quantidade, valor, ICMS e alíquota, quando informados no XML.

O CSV organiza os dados em blocos por nota, com um resumo seguido da tabela de produtos. É salvo em UTF-8 com BOM e usa ponto e vírgula como separador, formato que facilita a abertura em planilhas configuradas para o padrão brasileiro.

## ⚙️ Como funciona

1. `main.py` localiza `nfe.xml` e `nfe2.xml` na mesma pasta do programa.
2. `extracao.py` interpreta cada XML e extrai os campos da nota e dos itens.
3. Os namespaces XML são removidos da árvore em memória antes das consultas, permitindo localizar elementos tanto em XMLs com namespace quanto sem ele.
4. Campos ausentes recebem texto vazio. Itens sem o elemento de produto são ignorados, e a leitura do ICMS considera o grupo encontrado para aquele item, pois a estrutura varia conforme o CST/CSOSN.
5. Erros de leitura ou XML inválido são tratados por arquivo: o programa informa o problema e continua com os demais arquivos.
6. `main.py` grava o resultado em `nfe_detalhes.csv`, formatando valores numéricos no padrão brasileiro (vírgula decimal, ponto de milhar e prefixo `R$` para valores monetários).

## 📦 Requisitos

- Python 3.9 ou superior (não há dependências externas; são usadas bibliotecas da própria linguagem).

## 🚀 Como executar

Coloque os XMLs `nfe.xml` e `nfe2.xml` na pasta do projeto e execute:

```bash
python main.py
```

O relatório `nfe_detalhes.csv` será criado ou sobrescrito nessa mesma pasta. Se um arquivo esperado não existir, o programa informa isso e continua. Ao final, exibe a quantidade de notas processadas e itens exportados.

## 🗂️ Estrutura do projeto

```text
.
├── main.py             # Coordena a leitura dos arquivos e a gravação do CSV
├── extracao.py         # Faz o parsing do XML e extrai os dados
├── nfe.xml             # XML de exemplo
├── nfe2.xml            # Segundo XML de exemplo
└── nfe_detalhes.csv    # Relatório gerado pela execução
```

## 📌 Tratamento e limites

O projeto contempla XML malformado, arquivos que não podem ser lidos, campos ausentes, XMLs com ou sem namespace e variações na estrutura do grupo de ICMS. Um erro em um arquivo não impede a tentativa de processar os outros.

Atualmente, os nomes dos arquivos de entrada estão definidos diretamente em `main.py`. Para processar outros arquivos, ajuste a lista `arquivos_xml` no código. O programa extrai os campos disponíveis, mas não valida a NF-e contra um schema oficial nem verifica regras fiscais. Dados ausentes permanecem em branco no CSV.

> Os XMLs de exemplo contêm dados fictícios. Ao trabalhar com documentos reais, proteja informações fiscais e pessoais e evite publicar os arquivos ou o CSV em repositórios públicos.

## 👨‍💻 Desenvolvedor

**Cleverson dos Passos**

[![GitHub](https://img.shields.io/badge/GitHub-Cleverson10C-24292F?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Cleverson10C)
[![Portfólio](https://img.shields.io/badge/Portf%C3%B3lio-www.cleversondev.com.br-0F766E?style=for-the-badge)](https://www.cleversondev.com.br/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Cleverson%20dos%20Passos-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/cleverson-dos-passos/)
