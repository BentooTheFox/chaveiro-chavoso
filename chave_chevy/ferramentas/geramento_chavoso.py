from random import choice
from random import randint
from secrets import randbits
from secrets import token_urlsafe

try:
    from .nick_list import words
except:
    from nick_list import words


PERGUNTAR_TIPO_DE_SENHA = """Perfeito! Agora... Que tipo de senha você quer?
PIN (apenas números) ou cadeia de caracteres aleatórios?

Para escolher PIN, escreva 'pin'; do contrário, deixe em branco.
('pin'/EM BRANCO) >> """


def loop_padrao_de_geracao(
    mensagem_inicial="Qual nome quer dar para este login? (Deixe em branco para nick aleatório) >> ",
    gatilho=print,
    mensagem_de_confirmacao='"%s" está ok? [S/n] >> ',
):

    while True:

        # 'nome' aqui não significa nada, apenas
        # se chama assim para exemplificar um uso real
        # e para facilitar a visualização do significado
        # de cada coisa.

        nome = input(mensagem_inicial)
        nome = gatilho() if not nome else nome

        match input(
            mensagem_de_confirmacao
            if not "%s" in mensagem_de_confirmacao
            else mensagem_de_confirmacao % nome
        ).lower().strip():

            case None | "":
                print(nome, "confirmado então!")
                return nome


# Gerar login completo com: identificador, nickname/login e senha
def gerar_nickname():
    separador = choice(("_", "", "-","*","@"))
    nick = separador.join( [ str(choice(words)).capitalize() for i in range(2) ])
    return nick + str(randint(10, 99))


def gerar_senha(auto=False):
    usr = None if not auto else "cadeia"
    tamanho = "" if not auto else 12

    if not auto:
        while usr not in ("pin", "cadeia", ""):
            usr = input(PERGUNTAR_TIPO_DE_SENHA).lower().strip()

        while not (tamanho.isnumeric() and 100 >= int(tamanho) >= 4):
            tamanho = input(
                "Você quer que a senha tenha quantos dígitos? (min.: 4, recomendado: 12, max: 100) >> "
            )
            if not tamanho:
                tamanho = "12"

        tamanho = int(tamanho)

    if usr == "pin":
        return str(randbits(360))[:tamanho] # 360 porque em um teste com mais de
                                            # 1 bilhão de gerações, 100% das gerações
                                            # flutuavam entre 100 e 105 dígitos.

    else:
        senha = token_urlsafe(tamanho * 3 // 4) # Ajustando para a saída nas
                                                # funções do secrets saírem
        return senha                            # próxima do/no tamanho esperado.


if __name__ == "__main__":
    for i in range(30):
        print(gerar_nickname())
