import requests
from app.models.pagamentos_mensais_api import PagamentosMensais

class PagamentosMensaisServico:

    def __init__(self,url_api, pre_processador):
        self.url_api = url_api
        self.pre_processador = pre_processador

    def obter_e_processar(self):
        resposta = requests.get(self.url_api)
        resposta.raise_for_status()
        dados = resposta.json()
        dados_brutos = dados.get("values", [])

        processados = [self.pre_processador.processar(item) for item in dados_brutos]
        return processados
