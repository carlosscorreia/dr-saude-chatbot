# ChatBot de atendimento da clínica Dr. Saúde

LINHA = "=" * 40
CODIGO_ADMIN = "0110"

opcoes_menu = [
    "Marcação de consultas",
    "Retirada de exames",
    "Retorno de consultas",
    "Cancelar consulta",
    "Falar com o atendente",
    "Sair",
]

# Dicionário composto principal que centraliza todos os dados da clínica em um só lugar.
# Cada chave principal guarda outro dicionário (aninhamento):
# - "especialidades": {nome_especialidade: {"medico": str, "horarios": list}}
# - "consultas": {codigo_consulta: {"nome": str, "especialidade": str, "horario": str, "situacao": str}}
# - "exames": {protocolo: {"nome": str, "situacao": str}}
# - "contadores": {"consulta": int, "exame": int} -> evita códigos repetidos mesmo após cancelamentos
clinica = {
    "especialidades": {
        "Clínico Geral": {
            "medico": "Dr. Carlos Mendes",
            "horarios": ["08:00", "09:00", "10:00", "14:00"],
        },
        "Cardiologia": {
            "medico": "Dra. Ana Paula",
            "horarios": ["08:30", "13:00", "15:30"],
        },
        "Pediatria": {
            "medico": "Dr. Lucas Ferreira",
            "horarios": ["09:00", "11:00", "16:00"],
        },
        "Dermatologia": {
            "medico": "Dra. Juliana Costa",
            "horarios": ["10:30", "14:30"],
        },
    },
    "consultas": {},
    "exames": {},
    "contadores": {
        "consulta": 1001,
        "exame": 1001,
    },
}


def ler_numero(mensagem, maximo):
    # Repete a pergunta até a pessoa digitar um número de 0 a maximo
    while True:
        valor = input(mensagem).strip()
        if valor.isdigit() and int(valor) <= maximo:
            return int(valor)
        print(f"Opção inválida. Digite um número de 0 a {maximo}.")


def ler_nome():
    # Repete a pergunta até o nome ter apenas letras e espaços
    nome = input("Digite o nome completo: ").strip()
    while not nome.replace(" ", "").isalpha():
        print("Nome inválido. Use apenas letras.")
        nome = input("Digite o nome completo: ").strip()
    return nome.title()


def buscar_consultas(nome):
    # Devolve um dicionário composto {codigo: dados_consulta} apenas com as consultas do paciente
    encontradas = {}
    for codigo, consulta in clinica["consultas"].items():
        if consulta["nome"].lower() == nome.lower():
            encontradas[codigo] = consulta
    return encontradas


def escolher_horario(especialidade):
    # Acessa dois níveis do dicionário composto: clinica -> "especialidades" -> especialidade
    dados_esp = clinica["especialidades"][especialidade]
    livres = dados_esp["horarios"]


    if len(livres) == 0:
        print(f"\nNão há horários livres para {especialidade}.")
        return None

    print(f"\nHorários livres para {especialidade} ({dados_esp['medico']}):")
    for i in range(len(livres)):
        print(f"[ {i + 1} ] - {livres[i]}")
    print("[ 0 ] - Voltar")

    escolha = ler_numero("Escolha o horário: ", len(livres))
    if escolha == 0:
        return None
    return livres[escolha - 1]


def area_administrativa():
    opcoes_admin = [
        "Ver todas as consultas",
        "Registrar consulta realizada",
        "Ver todos os exames",
        "Cadastrar exame",
        "Liberar resultado de exame",
    ]

    while True:
        print(f"\n{LINHA}")
        print("        Área administrativa")
        print(LINHA)
        for i in range(len(opcoes_admin)):
            print(f"[ {i + 1} ] - {opcoes_admin[i]}")
        print("[ 0 ] - Sair da área administrativa")

        escolha = ler_numero("Escolha uma opção: ", len(opcoes_admin))

        if escolha == 0:
            return

        elif escolha == 1:
            consultas = clinica["consultas"]
            if len(consultas) == 0:
                print("\nNenhuma consulta registrada.")
            else:
                print("\nTodas as consultas:")
                # .items() retorna (codigo, dados) para cada consulta no dicionário composto
                for codigo, consulta in consultas.items():
                    print(
                        f"- [{codigo}] {consulta['nome']} | {consulta['especialidade']} | "
                        f"{consulta['horario']} | {consulta['situacao']}"
                    )

        elif escolha == 2:
            # Guarda os códigos das consultas que ainda aguardam atendimento
            pendentes = []
            for codigo, consulta in clinica["consultas"].items():
                if consulta["situacao"] in ["agendada", "retorno"]:
                    pendentes.append(codigo)

            if len(pendentes) == 0:
                print("\nNão há consultas aguardando atendimento.")
            else:
                print("\nConsultas aguardando atendimento:")
                for i in range(len(pendentes)):
                    codigo = pendentes[i]
                    c = clinica["consultas"][codigo]
                    print(f"[ {i + 1} ] - [{codigo}] {c['nome']} | {c['especialidade']} | {c['horario']}")
                print("[ 0 ] - Voltar")

                num = ler_numero("Qual consulta foi realizada? ", len(pendentes))
                if num != 0:
                    codigo = pendentes[num - 1]
                    consulta = clinica["consultas"][codigo]
                    # Atualiza a chave "situacao" diretamente dentro do dicionário daquela consulta
                    if consulta["situacao"] == "retorno":
                        consulta["situacao"] = "retorno realizado"
                    else:
                        consulta["situacao"] = "realizada"
                    print(f"\nAtendimento de {consulta['nome']} ({codigo}) registrado.")

        elif escolha == 3:
            exames = clinica["exames"]
            if len(exames) == 0:
                print("\nNenhum exame cadastrado.")
            else:
                print("\nTodos os exames:")
                for protocolo, dados in exames.items():
                    print(f"- Protocolo {protocolo} | {dados['nome']} | {dados['situacao']}")

        elif escolha == 4:
            print()
            nome = ler_nome()
            protocolo = str(clinica["contadores"]["exame"])
            clinica["contadores"]["exame"] += 1

            # Grava um novo dicionário dentro de clinica["exames"] usando o protocolo como chave
            clinica["exames"][protocolo] = {
                "nome": nome,
                "situacao": "em análise",
            }
            print(f"\nProtocolo {protocolo} gerado para {nome}.")

        elif escolha == 5:
            em_analise = []
            for protocolo, dados in clinica["exames"].items():
                if dados["situacao"] == "em análise":
                    em_analise.append(protocolo)

            if len(em_analise) == 0:
                print("\nNão há exames em análise.")
            else:
                print("\nExames em análise:")
                for i in range(len(em_analise)):
                    protocolo = em_analise[i]
                    print(f"[ {i + 1} ] - Protocolo {protocolo} | {clinica['exames'][protocolo]['nome']}")
                print("[ 0 ] - Voltar")

                num = ler_numero("Qual exame ficou pronto? ", len(em_analise))
                if num != 0:
                    protocolo = em_analise[num - 1]
                    clinica["exames"][protocolo]["situacao"] = "pronto"
                    print(f"\nResultado do protocolo {protocolo} liberado.")

        input("\nAperte Enter para continuar...")


print(LINHA)
print("       Bem-vindo ao Dr. Saúde!")
print(LINHA)

continuar = True

while continuar:
    print("\nEscolha uma das opções abaixo:\n")
    for i in range(len(opcoes_menu)):
        print(f"[ {i + 1} ] - {opcoes_menu[i]}")
    print(LINHA)

    opcao = input("Digite o número da opção desejada: ").strip()

    if opcao == "1":
        print("\nMarcação de consultas\n")
        especialidades = list(clinica["especialidades"].keys())
        for i in range(len(especialidades)):
            esp = especialidades[i]
            medico = clinica["especialidades"][esp]["medico"]
            print(f"[ {i + 1} ] - {esp} ({medico})")
        print("[ 0 ] - Voltar")

        escolha = ler_numero("Escolha a especialidade: ", len(especialidades))

        if escolha != 0:
            especialidade = especialidades[escolha - 1]
            hora = escolher_horario(especialidade)

            if hora is not None:
                nome = ler_nome()
                confirma = input(f"\nConfirmar {especialidade}, às {hora}, para {nome}? (s/n): ").strip().lower()

                if confirma in ["s", "sim"]:
                    codigo = f"C{clinica['contadores']['consulta']}"
                    clinica["contadores"]["consulta"] += 1

                    # Armazena a consulta no dicionário composto usando o código único como chave
                    clinica["consultas"][codigo] = {
                        "nome": nome,
                        "especialidade": especialidade,
                        "horario": hora,
                        "situacao": "agendada",
                    }
                    # Remove o horário da lista interna da especialidade
                    clinica["especialidades"][especialidade]["horarios"].remove(hora)
                    print(f"\nConsulta {codigo} marcada: {especialidade}, às {hora}, para {nome}.")
                else:
                    print("\nMarcação cancelada.")

    elif opcao == "2":
        protocolo = input("\nDigite o número do protocolo do exame: ").strip()

        # .get() busca o protocolo dentro de clinica["exames"] e retorna None se não existir
        encontrado = clinica["exames"].get(protocolo)

        if encontrado is None:
            print("\nProtocolo não encontrado. Confira o número no seu comprovante.")
        elif encontrado["situacao"] == "pronto":
            print(f"\nO exame de {encontrado['nome']} está pronto.")
            print("Pode retirar na recepção, de segunda a sexta, das 7h às 17h, com um documento com foto.")
        else:
            print(f"\nO exame de {encontrado['nome']} ainda está em análise. Tente de novo amanhã.")

    elif opcao == "3":
        nome = input("\nDigite seu nome completo: ").strip()
        encontradas = buscar_consultas(nome)

        realizadas = []
        tem_retorno = False
        for codigo, consulta in encontradas.items():
            if consulta["situacao"] == "realizada":
                realizadas.append(codigo)
            if consulta["situacao"] == "retorno":
                tem_retorno = True

        if len(encontradas) == 0:
            print("\nNão encontramos consultas nesse nome.")
        elif len(realizadas) == 0 and tem_retorno:
            print("\nSeu retorno já está marcado. Para cancelar, use a opção 4.")
        elif len(realizadas) == 0:
            print("\nNenhuma consulta sua está liberada para retorno.")
            print("O retorno fica disponível depois que a consulta é realizada.")
        else:
            print("\nConsultas realizadas:")
            for i in range(len(realizadas)):
                codigo = realizadas[i]
                c = clinica["consultas"][codigo]
                print(f"[ {i + 1} ] - [{codigo}] {c['especialidade']}, às {c['horario']}")
            print("[ 0 ] - Voltar")

            num = ler_numero("Para qual consulta deseja marcar o retorno? ", len(realizadas))

            if num != 0:
                codigo_original = realizadas[num - 1]
                original = clinica["consultas"][codigo_original]
                especialidade = original["especialidade"]
                hora = escolher_horario(especialidade)

                if hora is not None:
                    confirma = input(f"\nConfirmar retorno em {especialidade}, às {hora}? (s/n): ").strip().lower()

                    if confirma in ["s", "sim"]:
                        novo_codigo = f"C{clinica['contadores']['consulta']}"
                        clinica["contadores"]["consulta"] += 1

                        clinica["consultas"][novo_codigo] = {
                            "nome": original["nome"],
                            "especialidade": especialidade,
                            "horario": hora,
                            "situacao": "retorno",
                        }
                        clinica["especialidades"][especialidade]["horarios"].remove(hora)
                        original["situacao"] = "retorno marcado"
                        print(f"\nRetorno {novo_codigo} marcado: {especialidade}, às {hora}. O retorno é gratuito.")
                    else:
                        print("\nRetorno não marcado.")

    elif opcao == "4":
        nome = input("\nDigite seu nome completo: ").strip()

        ativas = []
        for codigo, consulta in buscar_consultas(nome).items():
            if consulta["situacao"] in ["agendada", "retorno"]:
                ativas.append(codigo)

        if len(ativas) == 0:
            print("\nNão encontramos consultas agendadas nesse nome.")
        else:
            print("\nSuas consultas agendadas:")
            for i in range(len(ativas)):
                codigo = ativas[i]
                c = clinica["consultas"][codigo]
                print(f"[ {i + 1} ] - [{codigo}] {c['especialidade']}, às {c['horario']} ({c['situacao']})")
            print("[ 0 ] - Voltar")

            escolha = ler_numero("Qual consulta deseja cancelar? ", len(ativas))

            if escolha != 0:
                codigo = ativas[escolha - 1]
                consulta = clinica["consultas"][codigo]
                confirma = input(f"\nCancelar {consulta['especialidade']}, às {consulta['horario']}? (s/n): ").strip().lower()

                if confirma in ["s", "sim"]:
                    # Remove a consulta diretamente pela chave no dicionário composto
                    del clinica["consultas"][codigo]

                    # Devolve o horário para a lista interna da especialidade e mantém ordenado
                    especialidade = consulta["especialidade"]
                    clinica["especialidades"][especialidade]["horarios"].append(consulta["horario"])
                    clinica["especialidades"][especialidade]["horarios"].sort()

                    # Se era um retorno, a consulta original volta a aceitar retorno
                    if consulta["situacao"] == "retorno":
                        for outra in clinica["consultas"].values():
                            if (
                                outra["nome"] == consulta["nome"]
                                and outra["especialidade"] == consulta["especialidade"]
                                and outra["situacao"] == "retorno marcado"
                            ):
                                outra["situacao"] = "realizada"

                    print(f"\nConsulta {codigo} cancelada. O horário das {consulta['horario']} está livre de novo.")
                else:
                    print("\nA consulta foi mantida.")

    elif opcao == "5":
        print("\nLigue para (00) 0000-0000, de segunda a sexta, das 7h às 19h.")

    elif opcao == "6":
        print("\nObrigado por utilizar o Dr. Saúde. Até logo!")
        continuar = False

    elif opcao == CODIGO_ADMIN:
        area_administrativa()

    else:
        print(f"\nOpção inválida! Por favor, digite um número de 1 a {len(opcoes_menu)}.")

    if continuar:
        input("\nAperte Enter para voltar ao menu...")

input("\nPressione Enter para fechar...")
