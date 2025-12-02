from sistema_crud import Aluno

class AlunoDB:

    def __init__(self):
        self.alunos = []

    def adicionarAluno(self):
        nome = input("Nome: ")
        matricula = input("Matrícula: ")
        nota = float(input("Nota: "))
        
        aluno = Aluno(nome, matricula, nota)
        self.alunos.append(aluno)

        print(f"Aluno {nome} cadastrado!\n")

    def listarAluno(self):
        if not self.alunos:
            print("Nenhum aluno cadastrado!\n")
            return
        
        print("\n-- LISTA DE ALUNOS --")
        for aluno in self.alunos:
            print(aluno)
        print()

    def atualizarAluno(self):
        if not self.alunos:
            print("Nenhum aluno cadastrado!\n")
            return
        
        matricula = input("Digite o número da matricula do aluno a ser atualizado?\n")
        for aluno in self.alunos:
            if aluno.matricula == matricula:
                novaNota = float(input("Digite a nova nota: "))
                if novaNota >= 0 and novaNota <= 10:
                    aluno.nota = novaNota

                    print(f"Nota do(a) aluno(a) {aluno.nome} atualizada!\n")
                    return
            
        print(f"Aluno(a) {aluno.nome} não encontrado")

    def deletarAluno(self):
        if not self.alunos:
            print("Nenhum aluno cadastrado!\n")
            return
        
        matricula = input("Qual o número da matrícula do aluno a ser deletado? \n")
        for aluno in self.alunos:
            if aluno.matricula == matricula:
                self.alunos.remove(aluno)
                print(f"Aluno {aluno.nome} foi deletado!\n")
                return
            else:
                print("Aluno não encontrado!")



    def menu(self):       
        while True:
            print("""-- Sistema de cadastro de alunos --
                1. Cadastrar aluno
                2. Listar alunos
                3. Atualizar aluno
                4. Excluir aluno
                5. Sair
                """)
        
            opcao = input("Escolha a opção: ")

            match opcao:
                case "1":
                    self.adicionarAluno()
                case "2":
                    self.listarAluno()
                case "3":
                    self.atualizarAluno()
                case "4":
                    self.deletarAluno()
                case "5":
                    print("Saindo do sistema...")
                    break
                case _:
                    print("Opção inválida! Tente novamente.\n")


if __name__ == "__main__":
    bancoDados = AlunoDB()
    bancoDados.menu()
