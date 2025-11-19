# === SISTEMA CLÍNICA VIDA+ ===
import os
from statistics import mean

# Lista principal que armazenará os dicionários de pacientes
pacientes = []

def limpar_tela():
    """Limpa o console para melhor visualização do menu."""
    # os.system('cls' if os.name == 'nt' else 'clear')
    print("\n" * 5) # Simula limpeza em ambientes onde o comando OS não funciona

def cadastrar_paciente():
    """Permite ao usuário cadastrar um novo paciente."""
    print("\n--- CADASTRO DE PACIENTE ---")
    nome = input("Nome do paciente: ").strip()
    if not nome:
        print("Nome não pode ser vazio.")
        return

    while True:
        try:
            idade = int(input("Idade: "))
            if idade <= 0 or idade > 120:
                raise ValueError
            break
        except ValueError:
            print("Erro: A idade deve ser um número inteiro válido entre 1 e 120.")

    telefone = input("Telefone: ").strip()

    # Cria o dicionário do paciente e adiciona à lista
    novo_paciente = {
        "nome": nome,
        "idade": idade,
        "telefone": telefone
    }
    pacientes.append(novo_paciente)
    print("\nPaciente cadastrado com sucesso!")

def ver_estatisticas():
    """Calcula e exibe estatísticas básicas sobre os pacientes."""
    print("\n--- ESTATÍSTICAS DA CLÍNICA ---")

    if not pacientes:
        print("Nenhum paciente cadastrado para calcular estatísticas.")
        return

    # 1. Número total de pacientes
    total_pacientes = len(pacientes)
    print(f"Número total de pacientes cadastrados: {total_pacientes}")

    # Lista de idades
    idades = [p['idade'] for p in pacientes]

    # 2. Idade média dos pacientes
    idade_media = mean(idades) if idades else 0
    print(f"Idade média dos pacientes: {idade_media:.2f} anos")

    # 3. Paciente mais novo e mais velho
    paciente_mais_novo = min(pacientes, key=lambda p: p['idade'])
    paciente_mais_velho = max(pacientes, key=lambda p: p['idade'])

    print(f"Paciente mais novo: {paciente_mais_novo['nome']} ({paciente_mais_novo['idade']} anos)")
    print(f"Paciente mais velho: {paciente_mais_velho['nome']} ({paciente_mais_velho['idade']} anos)")

def buscar_paciente():
    """Busca um paciente pelo nome (busca parcial insensível a maiúsculas/minúsculas)."""
    print("\n--- BUSCAR PACIENTE ---")
    termo_busca = input("Digite o nome ou parte do nome do paciente: ").strip().lower()

    if not termo_busca:
        print("O termo de busca não pode ser vazio.")
        return

    encontrados = [
        p for p in pacientes
        if termo_busca in p['nome'].lower()
    ]

    if encontrados:
        print(f"\n{len(encontrados)} paciente(s) encontrado(s):")
        for i, p in enumerate(encontrados):
            print(f"--- Resultado {i+1} ---")
            print(f"Nome: {p['nome']}")
            print(f"Idade: {p['idade']}")
            print(f"Telefone: {p['telefone']}")
            print("-" * 15)
    else:
        print(f"Nenhum paciente encontrado com o termo '{termo_busca}'.")

def listar_todos_pacientes():
    """Exibe todos os pacientes cadastrados de forma organizada."""
    print("\n--- LISTA DE TODOS OS PACIENTES ---")
    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    # Ordena a lista por nome para melhor organização
    pacientes_ordenados = sorted(pacientes, key=lambda p: p['nome'])

    for i, p in enumerate(pacientes_ordenados):
        print(f"[{i + 1}] Nome: {p['nome'].ljust(30)} | Idade: {str(p['idade']).ljust(3)} | Tel: {p['telefone']}")
    print("-" * 60)

def menu_principal():
    """Exibe o menu principal e gerencia o loop de execução."""
    while True:
        limpar_tela()
        print("=" * 30)
        print("=== SISTEMA CLÍNICA VIDA+ ===")
        print("=" * 30)
        print("1. Cadastrar paciente")
        print("2. Ver estatísticas")
        print("3. Buscar paciente")
        print("4. Listar todos os pacientes")
        print("5. Sair")
        print("-" * 30)

        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            cadastrar_paciente()
        elif escolha == '2':
            ver_estatisticas()
        elif escolha == '3':
            buscar_paciente()
        elif escolha == '4':
            listar_todos_pacientes()
        elif escolha == '5':
            print("\nObrigado por utilizar o Sistema Clínica Vida+. Encerrando...")
            break
        else:
            print("\nOpção inválida. Por favor, escolha um número de 1 a 5.")

        input("\nPressione ENTER para continuar...") # Pausa a tela para visualização

if __name__ == "__main__":
    menu_principal();