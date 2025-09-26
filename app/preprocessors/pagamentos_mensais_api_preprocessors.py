from app.models.pagamentos_mensais_api import PagamentosMensais

class PagamentosMensaisProcessador:
    def processar(self, data):

        data_str = data.get("AnosMes")
        quantidade_pix = int(data.get("quantidadePix",0))
        valor_pix = float(data.get("valorPix",0))
        quantidade_ted = int(data.get("quantidadeTED",0))
        quantidade_boleto = int(data.get("quantidadeBoleto",0))
        valor_boleto = float(data.get("valorBoleto",0))


        return PagamentosMensais(
            data_str, quantidade_pix, valor_pix, quantidade_ted, quantidade_boleto, valor_boleto  
        )
    





