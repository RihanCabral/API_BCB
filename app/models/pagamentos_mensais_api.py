class PagamentosMensais:

    def __init__(self, AnoMes, quantidadePix, valorPix, quantidadeTED, 
                 quantidadeBoleto, valorBoleto):
        self.AnoMes = AnoMes
        self.quantidadePix = quantidadePix
        self.valorPix = valorPix
        self.quantidadeTED = quantidadeTED
        self.quantidadeBoleto = quantidadeBoleto
        self.valorBoleto = valorBoleto

    def to_dict(self):
        return {
            "AnoMes": self.AnoMes,
            "quantidadePix": self.quantidadePix,
            "valorPix": self.valorPix,
            "quantidadeTED": self.quantidadeTED,
            "quantidadeBoleto": self.quantidadeBoleto,
            "valorBoleto": self.valorBoleto
        }