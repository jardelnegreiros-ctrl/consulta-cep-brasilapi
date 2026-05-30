import re
import requests


def limpar_cep(cep):
    """
    Remove tudo que não for número.
    Exemplo:
    62.010-000 vira 62010000
    """
    return re.sub(r"\D", "", cep)


def validar_cep(cep):
    """
    Verifica se o CEP tem exatamente 8 números.
    """
    cep_limpo = limpar_cep(cep)
    return len(cep_limpo) == 8


def consultar_cep(cep):
    """
    Consulta um CEP na BrasilAPI.
    Primeiro tenta a versão v2.
    Se não encontrar, tenta a versão v1.
    """

    cep_limpo = limpar_cep(cep)

    if not validar_cep(cep_limpo):
        raise ValueError("CEP inválido. Digite um CEP com 8 números.")

    urls = [
        f"https://brasilapi.com.br/api/cep/v2/{cep_limpo}",
        f"https://brasilapi.com.br/api/cep/v1/{cep_limpo}"
    ]

    ultimo_status = None

    for url in urls:
        resposta = requests.get(url, timeout=30)
        ultimo_status = resposta.status_code

        if resposta.status_code == 200:
            dados = resposta.json()
            return dados

        if resposta.status_code == 404:
            continue

        raise Exception(f"Erro ao consultar API. Status: {resposta.status_code}")

    raise ValueError(f"CEP não encontrado nas versões v1 e v2. Último status: {ultimo_status}")


if __name__ == "__main__":
    from banco import criar_tabela, salvar_cep, carregar_ceps

    # CEP de teste conhecido
    cep_teste = "62360000"

    criar_tabela()

    resultado = consultar_cep(cep_teste)
    salvar_cep(resultado)

    print("Consulta realizada e salva com sucesso.")
    print(resultado)

    print("\nHistórico salvo no banco:")
    df = carregar_ceps()
    print(df.head())