import time
import rpyc
from rpyc.utils.server import ThreadedServer
import random

ENDERECO_LOCAL = "localhost"
PORTA_CONEXAO = 18861

class ServicoOperacoesRPC(rpyc.Service):
    """
    Métodos expostos pelo servidor RPC.
    Tudo que começa com exposed_ pode ser chamado remotamente.
    """

    dados_armazenados = []

    def exposed_somar(self, valor1, valor2):
        return valor1 + valor2

    def exposed_ordenar_int(self, lista_inteiros):
        for idx1 in range(len(lista_inteiros)):
            for idx2 in range(len(lista_inteiros) - 1 - idx1):
                if lista_inteiros[idx2] > lista_inteiros[idx2 + 1]:
                    lista_inteiros[idx2], lista_inteiros[idx2 + 1] = lista_inteiros[idx2 + 1], lista_inteiros[idx2]
        return lista_inteiros
    
    def exposed_anagrama(self, termo):
        caracteres = list(termo)
        random.shuffle(caracteres)

        texto_embaralhado = "".join(caracteres)

        return texto_embaralhado
    
    def exposed_maiusculas(self, string_original):
        return str(string_original).upper()

    def exposed_adicionar_item(self, novo_elemento):
        self.__class__.dados_armazenados.append(novo_elemento)
        return self.__class__.dados_armazenados

    def exposed_listar_itens(self):
        return self.__class__.dados_armazenados

    def exposed_limpar_itens(self):
        self.__class__.dados_armazenados.clear()
        return self.__class__.dados_armazenados

    def exposed_demorar(self, tempo_espera):
        """
        Simula processamento lento no servidor para mostrar RPC síncrono.
        """
        tempo_espera = int(tempo_espera)
        time.sleep(tempo_espera)
        return f"Servidor demorou {tempo_espera} segundo(s) para responder"


if __name__ == "__main__":
    print(f"Servidor RPC iniciado em {ENDERECO_LOCAL}:{PORTA_CONEXAO}")
    servidor_rpc = ThreadedServer(ServicoOperacoesRPC, hostname=ENDERECO_LOCAL, port=PORTA_CONEXAO)
    servidor_rpc.start()