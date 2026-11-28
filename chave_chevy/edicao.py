# TODO -> Sisteminha de pesquisa para encontrar nicks mais rápido

from time import sleep

try:
    from database import gerenciamento_de_dados
    from ferramentas import artista_artoso, imprimir_tabela
    from seguridad import log_logoso
    from objetos.tela import Tela
except:
    from .database import gerenciamento_de_dados
    from .ferramentas import artista_artoso, imprimir_tabela
    from .seguridad import log_logoso
    from .objetos.tela import Tela
log_logoso._setup_logger()


#region Banner & Deco

PETER = artista_artoso.construir_coloracao_rgb(r=233, g=138, b=158) + r"""
⠀⠀⠀⢀⠀⠀⠀⠀⠀⠀⠀⣀⣀⡤⠤⠤⠤⣄⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⢴⠋⠙⠳⣤⡀⣠⠖⠋⠁⠀⠀⠀⠀⠀⠀⠀⠉⠓⠤⡀⣠⡴⠟⠛⣷⠀⠀
⠀⠀⠈⠳⢤⣀⢈⠟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⢏⣀⣠⡴⠋⠀⠀
⢀⣠⣤⣄⣄⣉⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣇⣡⣤⡴⣦⣀
⢹⣅⡀⠀⠀⠈⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡏⠁⠀⢀⣠⠏
⠀⠈⠙⠉⢋⣉⣇⠀⠀⣾⣷⠄⠀⠀⠀⠀⠀⠀⠀⢴⣿⡆⠀⢀⣿⡙⠋⠋⠀⠀
⠀⠀⢤⠶⠋⠉⢈⣦⡀⠈⠉⠀⠀⠀⠉⠉⠉⠀⠀⠀⠉⠀⣠⣎⠈⠉⠛⢷⡀⠀
⠀⠀⠻⣤⣤⠶⠋⠀⠈⠑⠠⠄⣀⣀⣀⣀⣀⣀⡀⠤⠐⠉⠀⠈⠻⠶⠖⠶⠃⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠃⠤⡀⠀⡠⠤⢱⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡎⠀⠉⠁⠀⠉⠉⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡇⢀⠤⡀⠀⡠⢄⢀⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠢⣀⣀⣀⣈⡠⠊⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡌⡇⠀⣎⠇
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢡⡇⣸⠜
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠓⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
""" + artista_artoso.RESET

MENU = f"""
Este é o menu de {artista_artoso.filtro_arco_iris("EDIÇÃO")}.

Funciona assim:
- Escolha um nick/perfil existente
- O programa guiará você para que edite respectivamente: nick/perfil, senha.

🦊 < Você consegue!

[0] - Iniciar edição
[1] - Voltar

(Dê enter para começar ou 1 ou '/back' para voltar) >>> """

#endregion


#region Func

@log_logoso.run_function
def escolher_perfil():
    print()
    usr = input(
        "Digite o id do login a ser editado ou '/lista' para rever a lista do começo - para cancelar digite '/cancelar' >> "
    )
    if usr.isnumeric() and int(usr) >= 0:
        login_consultado = gerenciamento_de_dados.consultar_login_por(
            credencial=int(usr), metodo=gerenciamento_de_dados.ID
        )
        return login_consultado

    return usr.lower().strip()


@log_logoso.run_function
def iniciar_edicao_de_perfil(perfil: tuple[str, str]) -> tuple:
    print("Maravilha, parceir@! Vamos editar esse treco e deixar com a sua cara!")
    nome = perfil[0]
    senha = perfil[1]

    # Nome
    novo_nome = input(
        "Vamos começar pelo NOME/NICK. \n"
        + f"Atual: {artista_artoso.construir_coloracao(cor_do_texto=artista_artoso.Cores.AMARELO)}{nome} \n"
        + "Que nome deseja pôr? (Deixe em branco para pular e manter como está) >> "
    )

    # Senha
    nova_senha = input(
        "Perfeito. Quase acabando, companheir@! Vamos ver sua SENHA. \n"
        + f"Atual: {artista_artoso.construir_coloracao(cor_do_texto=artista_artoso.Cores.CIANO)}{senha} \n"
        + "Como deve ser a senha nova? (Deixe em branco para pular e manter como está) >> "
    )

    
    nome = novo_nome if not novo_nome.strip() in (novo_nome, "") else nome
    senha = nova_senha if not nova_senha.strip() in (senha, "") else senha


    return (nome, senha) # Fatal


@log_logoso.run_function
def iniciar_loop():
    # Intro
    print(PETER)
    sleep(.75)
    if input(MENU) in ["1", "voltar", "/back", "/voltar"]:
        return Tela.PRINCIPAL
    print(artista_artoso.sucesso("Muito bem!"))

    # Preparação de dados:
    logins = gerenciamento_de_dados.consultar_logins()
    if not logins:
        input(
            artista_artoso.erro(
                "Amig@, você não pode editar logins porque você não criou NENHUM ainda!\n")
            +   "Pressione Enter para voltar.")
        return Tela.PRINCIPAL

    imprimir_tabela.clear()

    # Loop principal
    while True:
        print(
            artista_artoso.aviso(
                "Quando encontrar o ID do login desejado,"
                +
                " pressione Ctrl + C para poder acessar."
            )
        )
        sleep(2)

        try:
            imprimir_tabela.imprimir_tabela(logins, itens_por_pagina=30)
            raise KeyboardInterrupt

        except KeyboardInterrupt:
            perfil_escolhido = escolher_perfil()
            try: perfil_escolhido[0] and perfil_escolhido[1]
            except (IndexError, TypeError):
                continue

            match perfil_escolhido:
                case "/lista":
                    continue

                case "/cancelar":
                    return Tela.PRINCIPAL

                case _:
                    perfil_editado = iniciar_edicao_de_perfil(perfil_escolhido)
                    gerenciamento_de_dados.inserir_login(perfil_editado)
                    if input("Deseja editar ou perfil? [s/N] >> ") in ["", "n", "no", "nope", "nao", "não"]:
                        gerenciamento_de_dados.salvar()
                        return Tela.PRINCIPAL

                    else:
                        gerenciamento_de_dados.salvar()
                        continue
        
#endregion


if __name__=='__main__':
    # iniciar_loop()
    dados = ("BentooTheFox", "B3nt00", )
    perfil_editado = iniciar_edicao_de_perfil(dados)
    print(f"{perfil_editado=}")