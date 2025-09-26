from app.config import Configuracao
from app.repositores.pagamentos_mensais_api_repositores import PagamentosMensaisRepositorio
from app.services.pagamentos_mensais_api_servicos import PagamentosMensaisServico
from app.preprocessors.pagamentos_mensais_api_preprocessors import PagamentosMensaisProcessador
from app.utils.seguranca import uri_valida

def main():

    if not uri_valida(Configuracao.MONGO_URI):
        raise ValueError("MONGO_URI inválida!")
    
    repositorio = PagamentosMensaisRepositorio(Configuracao.MONGO_URI, Configuracao.MONGO_DB) = PagamentosMensaisProcessador()
    servico =