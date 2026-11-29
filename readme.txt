# Chaveiro Chavoso 🗝

> Simples Gerenciador de Perfis/Senhas

![Python](https://img.shields.io/badge/Python-yellow)
![MIT](https://img.shields.io/badge/license-MIT-darkgreen)
![Sem IA](https://img.shields.io/badge/Sem_IA-F97316)
![Bentoo](https://img.shields.io/badge/Bentoo_:3-F97316)

#### ⚠ Antes de mais nada, um aviso:
**O CHAVEIRO-CHAVOSO _NÃO_ SUBSTITUI AUTENTICADORES REAIS E _NÃO_ É RECOMENDADO PARA CONFIAR SENHAS DE GRANDE IMPORTÂNCIA - FAÇA POR CONTA E RISCO. Em breve, farei com que ele seja mais confiável, mas por hora, EVITE pôr credenciais importantes**.

## 📝 Descrição

O Chaveiro-Chavoso é um gerenciador de senhas 100% local e fácil de usar, construído em Python puro (vanilla), construído com um padrão _semelhante_ à Máquina de Estados clássica:
- Cada menu/tela = função/contexto isolado
- Todo o assunto de um contexto X, NUNCA deve interferir no contexto de Y


### 🛠 Ferramentas que o Programa Utiliza:
- SQLite3
- Random
- Pathlib
- Logging

### ✨ Funcionalidades
- Geração de nicks
- Geração de senhas (PIN e cadeia de caracteres)
- Edição direta de perfis gerados
- Controle total pertence ao usuário
- ZERO conexão com a rede


### 📦 Como Obter o Programa:
#### Método 1 - Via Git:
```cmd
git clone https://github.com/BentooTheFox/Chaveiro-Chavoso
```

---
#### Método 2 - Sem Git:
Passo 1: Baixe o código (.zip) [neste repositório](https://github.com/BentooTheFox/Chaveiro-Chavoso)

Passo 2: Extraia onde desejar

---
#### Método 3 - Sem Git e sem Python:
Passo 1: Baixe o programa na versão RELEASE [neste repositório](https://github.com/BentooTheFox/Chaveiro-Chavoso)

Passo 2: Execute e seja feliz :3


## 💻 Como Usar o Programa 🐍:
Pré-requisitos:
- [Python 3+](https://www.python.org/)

Passo 1: Navegue até a pasta baixada (Chaveiro-Chavoso)
```cmd
cd Chaveiro-Chavoso
```

Passo 2: Inicie o programa
```cmd
python main.py
```


## ⚠ Aviso Importante:
 **O CHAVEIRO-CHAVOSO _NÃO_ SUBSTITUI AUTENTICADORES REAIS E _NÃO_ É RECOMENDADO PARA CONFIAR SENHAS DE GRANDE IMPORTÂNCIA - FAÇA POR CONTA E RISCO. Em breve, farei com que ele seja mais confiável, mas por hora, EVITE pôr credenciais importantes**.


---
# ESTRUTURA DO PROJETO


### 🖥 MENUS/TELAS (chave_chevy/*.py):
Todo menu contém 3 partes fundamentais:

### 1- Texto/Painel:
Mostra ao usuário onde ele está e o que está acontecendo no momento, um ESTADO. Geralmente neste padrão:

        ARTE ASCII
        BANNER/Instrução

        [opções disponíveis/orientação]

        99 - Voltar/Sair
        ------

        >> prompt de input e aguardar movimento do usuário
---
### 2- Instrução + 3- Resposta ao programa principal:
Diz ao usuário o que o PROGRAMA espera que o usuário faça/diga. Nessa parte, dedico-me a impedir o usuário de avançar e TAMBÉM o programa de quebrar caso haja alguma resposta inválida. Em outras palavras, o usuário ficará "preso" aqui até que responda de forma válida OU que feche o programa. Exemplo (meramente explicativo):
        
        while True:
            # ... Kool Kode
            if INVALID:
                print("Ops! Try again brah")
                continue

            return DESTINY # <--- Esse retorno é a própria Parte 3


MANTRA: "MENU NÃO É PAINEL DE CONTROLE, É ORIENTADOR."
