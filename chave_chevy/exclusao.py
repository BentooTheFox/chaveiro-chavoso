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


# region Banner & Deco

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
Este é o menu de {artista_artoso.erro("EXCLUSÃO")}.

Funciona assim:
- Escolha um nick/perfil existente
- O programa guiará você para que APAGUE o mesmo.

🦊 < Cuidado hein!

[0] - Selecionar perfil para APAGAR
[1] - Voltar

(Dê enter para começar ou 1 ou '/back' para voltar) >>> """

# endregion


# region Func


@log_logoso.run_function
def escolher_perfil():
    print()
    usr = input(
        "Digite o id do login a ser APAGADO "
        + "ou '/lista' para rever a lista do começo "
        + "- para cancelar digite '/cancelar' >> "
    )
    if (
        usr.isnumeric()
        and int(usr) >= 0
        and gerenciamento_de_dados.consultar_login_por(credencial=int(usr))
    ):

        return int(usr)

    return usr.lower().strip()


@log_logoso.run_function
def iniciar_exclusao_de_perfil(id_do_perfil: int) -> tuple:
    perfil = gerenciamento_de_dados.consultar_login_por(
        id_do_perfil, metodo=gerenciamento_de_dados.ID
    )

    if not perfil:
        print(artista_artoso.erro("Ops! Esse perfil não existe, colega."))
        return

    print(artista_artoso.aviso("Atenção! Confira com cuidado, pois NÃO há resgate!"))

    if input(
        f"Tem certeza que deseja excluir o perfil {id_do_perfil} (S/n)?\n{perfil}"
    ) in ("", "s", "y"):
        gerenciamento_de_dados.excluir_perfil(id_do_perfil)
        print(artista_artoso.sucesso("Perfil excluído com sucesso"))

    else:
        print(artista_artoso.sucesso("O perfil ainda vive!!"))


@log_logoso.run_function
def iniciar_loop():
    # Intro
    print(PETER)
    sleep(0.75)
    if input(MENU) in ["1", "voltar", "/back", "/voltar"]:
        return Tela.PRINCIPAL
    print(artista_artoso.sucesso("Muito bem!"))

    # Preparação de dados:
    logins = gerenciamento_de_dados.consultar_logins()
    if not logins:
        input(
            artista_artoso.erro(
                "Amig@, você não pode editar logins porque você não criou NENHUM ainda!\n"
            )
            + "Pressione Enter para voltar."
        )
        return Tela.PRINCIPAL

    imprimir_tabela.clear()

    # Loop principal
    while True:
        print(
            artista_artoso.aviso(
                "Quando encontrar o ID do login desejado,"
                + " pressione Ctrl + C para poder acessar."
            )
        )
        sleep(2)

        try:
            imprimir_tabela.imprimir_tabela(logins, itens_por_pagina=30)
            raise KeyboardInterrupt

        except KeyboardInterrupt:
            perfil_escolhido = escolher_perfil()

            match perfil_escolhido:
                case "/lista":
                    continue

                case "/cancelar":
                    return Tela.PRINCIPAL

                case _:
                    iniciar_exclusao_de_perfil(perfil_escolhido)
                    gerenciamento_de_dados.salvar()
                    return Tela.PRINCIPAL


# endregion


if __name__ == "__main__":
    # iniciar_loop()
    dados = (
        "BentooTheFox",
        "B3nt00",
    )
    # perfil_editado = iniciar_exclusao_de_perfil(dados)
    # print(f"{perfil_editado=}")
    iniciar_loop()
