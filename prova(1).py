from datetime import date, timedelta

#renavam
def validar_renavam(renavam):
    renavam = renavam.strip()

    if not renavam.isdigit():
        return False

    if len(renavam) != 11:
        return False

    return True
#parte das empresas
# Classe das empresas

class Empresa:
    def __init__(self, nome, cnpj):
        self.nome = nome
        self.cnpj = cnpj

    def get_nome(self):
        return self.nome

    def get_cnpj(self):
        return self.cnpj

    def set_nome(self, nome):
        self.nome = nome

    def set_cnpj(self, cnpj):
        self.cnpj = cnpj

    def __str__(self):
        return f"Empresa: {self.nome} | CNPJ: {self.cnpj}"

#parte dos clientes
class Cliente:
    
    clientes = {}

    def __init__(self, nome, endereco, cpf, codigo, idade):
        self.nome = nome
        self.endereco = endereco
        self.cpf = cpf
        self.codigo = codigo
        self.idade = idade
        self.dias_estadias = 0
        self.historico_reservas = []
       
        Cliente.clientes[self.codigo] = {
            'Nome': self.nome,
            'Endereço': self.endereco,
            'CPF': self.cpf,
            'Codigo': self.codigo,
            'Idade': self.idade,
            'Historico reservas': self.historico_reservas
        }
    
    def __str__(self):
        return f"Nome: {self.nome}. Endereço do cliente: {self.endereco}. CPF: {self.cpf}. ID: {self.codigo}; Codigo: {self.codigo}. Idade: {self.idade}. Historico reservas: {[r for r in self.historico_reservas]}"

#parte das empresas




#partes dos veiculos
class Veiculo:
    Veiculos = {}

    def __init__(self, renavam, modelo, quilometragem_total, preco_diaria, status=False):
        self.renavam = renavam
        self.modelo = modelo
        self.quilometragem_total = quilometragem_total
        self.preco_diaria = preco_diaria
        self.locado = status

        Veiculo.Veiculos[renavam] = {
            'Modelo': self.modelo,
            'Quilometragem total': self.quilometragem_total,
            'Preço diária': self.preco_diaria,
            'Locado': self.locado
        }

    def __str__(self):
        status = "Locado" if self.locado else "Disponível"
        return f"RENAVAM: {self.renavam} | Modelo: {self.modelo} | Km total: {self.quilometragem_total} | Diária: R$ {self.preco_diaria:.2f} | Status: {status}"

    def IniciarLocacao(self):
        self.locado = True

    def FinalizarLocacao(self, quilometragemRodada):
        self.quilometragem_total += quilometragemRodada
        self.locado = False

class Reserva:
    
    def __init__(self, dono_reserva, Veiculo_reservado, data_chekin, dias):
       
        self.dono_reserva = dono_reserva
        self.Veiculo_reservado = Veiculo_reservado
        self.data_chekin = data_chekin
        self.data_chekout = data_chekin + timedelta(days=dias)
        self.status = 'Confirmada'
    
    def __str__(self):
       
        return f"Dono da reserva: {self.dono_reserva}. Veiculo reservado: {self.Veiculo_reservado}. Data do check-in: {self.data_chekin}. Data do check-out: {self.data_chekout}, Status da reserva: {self.status}"


class GerenciadordeReservas:
    
    
    def __init__(self):
        self.Veiculos = []
        self.clientes = []
        self.reservas = []
        self.reservas_arquivo = 'Projeto POO e flet/reserva.txt'
    
    
    def adicionar_Veiculo(self, renavam, modelo, quilometragem_total, preco_diaria):
        if not validar_renavam(renavam):
            print("RENAVAM inválido. Ele deve conter exatamente 11 números.")
            return

        if renavam in [v.renavam for v in self.Veiculos]:
            print("Esse RENAVAM já está cadastrado no sistema.")
            return

        veiculo = Veiculo(renavam, modelo, quilometragem_total, preco_diaria, False)
        self.Veiculos.append(veiculo)

        print(f"Veículo de RENAVAM {renavam} cadastrado com sucesso!")
        return veiculo

    def adicionar_cliente(self, nome, endereco, cpf, codigo, idade):
    
        if codigo in [c.codigo for c in self.clientes]:
            print('O cliente ID já está cadastrado')
            return
        
        cliente = Cliente(nome, endereco, cpf, codigo, idade)
        self.clientes.append(cliente)

        print(f'Cliente {nome} cadastrado com sucesso!')
        return cliente
    
    def listar_Veiculos(self):
        
        if self.Veiculos:
            print('Veiculos do Hotel:')
            for Veiculo in self.Veiculos:
                print(Veiculo)
        else:
            print('Nenhum Veiculo encontrado.')

    def reservar_Veiculo(self, renavam, id_cliente, dias: int):
        veiculo = self.buscar_Veiculo(renavam)

        if not veiculo:
            print("Nenhum veículo encontrado com esse RENAVAM.")
            return

        cliente = self.buscar_cliente(id_cliente)

        if not cliente:
            print("Nenhum cliente encontrado.")
            return

        if veiculo.locado:
            print("O veículo já está locado.")
            return

        cliente.dias_estadias = dias

        reserva = Reserva(cliente, veiculo, date.today(), dias)

        veiculo.IniciarLocacao()

        print(f"Locação feita para {cliente.nome} no veículo de RENAVAM {veiculo.renavam}!")
        self.reservas.append(reserva)
        cliente.historico_reservas.append(reserva)

        return reserva

    @staticmethod
    def pagamento(preco_estadia, dias_estadias):
        
        preco = preco_estadia * dias_estadias
        return preco

    def buscar_cliente(self,id_cliente):
      
        return next((h for h in self.clientes if h.codigo ==id_cliente),None)
    
    def buscar_Veiculo(self, renavam):
        return next((v for v in self.Veiculos if v.renavam == renavam), None)
    
    def liberar_Veiculo(self, renavam, id_cliente, quilometragem_rodada):
        veiculo = self.buscar_Veiculo(renavam)

        if not veiculo:
            print("Nenhum veículo encontrado.")
            return

        cliente = self.buscar_cliente(id_cliente)

        if not cliente:
            print("Cliente não encontrado.")
            return

        if veiculo.locado:
            pagar_estadia = self.pagamento(veiculo.preco_diaria, cliente.dias_estadias)

            veiculo.FinalizarLocacao(quilometragem_rodada)

            print(f"Veículo {veiculo.renavam} liberado.")
            print(f"Quilometragem atualizada: {veiculo.quilometragem_total} km")
            print(f"Valor total a pagar: R$ {pagar_estadia:.2f}")
        else:
            print("O veículo já está disponível.")

    def informacoes_clientes(self):
        
        if self.clientes:
            print('Clientes registrados:')
            for cliente in self.clientes:
                print(cliente)
        else:
            print('Nenhum cliente adicionado.')

    def remover_cliente(self, id_cliente):
        
        cliente = self.buscar_cliente(id_cliente)
        if not cliente:
            print('Cliente ID não encontrado.')
            return
        self.clientes.remove(cliente)
        print(f'Cliente {cliente.nome} removido com sucesso!')

    def cancelar_reserva(self, id_cliente):
        
        reserva = next((r for r in self.reservas if r.dono_reserva.codigo == id_cliente), None)
        if reserva:
            self.reservas.remove(reserva)
            reserva.status = 'Cancelada'
            reserva.Veiculo_reservado.liberar()
            print(f'Reserva para {reserva.dono_reserva.nome} foi cancelada.')
        else:
            print('Reserva não encontrada.')

    def salvar_dados(self):


        try: 
            with open(self.reservas_arquivo,'a',encoding='utf-8') as arquivo:
                for reserva in self.reservas:
                    arquivo.write(str(reserva) + '\n')
                print('Dados salvos com sucesso!')
        except FileNotFoundError:
            print('Error na hora de salvar os dados')
    
    def ler_dados(self):

        try:
            with open(self.reservas_arquivo, 'r', encoding='utf-8') as arquivo:
                dados = arquivo.readlines()
                for linha in dados:
                    print(linha.strip())
        except FileNotFoundError:
            print('Arquivo não encontrado')

    def menu(self):
       
        opcoes = ['Adicionar Veiculo','Adicionar Cliente','Listar Clientes','Reservar Veiculo','Liberar Veiculo','Cancelar Reserva','Listar Veiculos','Salvar Dados','Ler Dados','Sair']
        tipos_Veiculos = ['Single','Double','Suite']
        print('--------SISTEMA DE GERENCIAMENTO DE RESERVAS--------')

        while True: 
            for i, opcao in enumerate(opcoes,1):
                print(f'{i} - {opcao}')
            try:
                escolha = int(input('Escolha uma opção do catalogo: '))
            except ValueError:
                print('Entrada invalida.Insira um numero correspondente ao menu')
                continue
            match escolha:
                case 1:
                    try:
                        renavam = input("Digite o RENAVAM do veículo: ").strip()

                        if not validar_renavam(renavam):
                            print("RENAVAM inválido. Ele deve conter exatamente 11 números.")
                            continue

                        modelo = input("Digite o modelo do veículo: ")

                        quilometragem_total = float(input("Digite a quilometragem total do veículo: "))

                        preco_diaria = float(input(f"Preço diário do veículo {renavam}: "))

                        self.adicionar_Veiculo(renavam, modelo, quilometragem_total, preco_diaria)

                    except ValueError:
                        print("Erro, certifique-se de que as entradas para o veículo estão válidas.")
                case 2:
                    try:
                        nome = input('Nome do cliente: ')
                        endereco = input('Endereço do cliente: ')
                        cpf = input('CPF do cliente: ')
                        idade = int(input('Idade do cliente: '))
                        id_cliente = int(input('Id do cliente: '))

                        self.adicionar_cliente(nome, endereco, cpf, id_cliente, idade)

                    except ValueError:
                        print('Erro, certifique-se de que as entradas do cliente são válidas.')

                case 3:
                    self.informacoes_clientes()
                case 4:
                    try:
                        renavam = input('RENAVAM do veículo para a locação: ').strip()
                        id_cliente = int(input('Id do cliente: '))
                        dias = int(input('Dias para a locação: '))

                        self.reservar_Veiculo(renavam, id_cliente, dias)

                    except ValueError:
                        print('Erro ao reservar o veículo. Certifique-se de que as entradas são válidas.')
                case 5:
                    try:
                        renavam = input('RENAVAM do veículo que será liberado: ').strip()
                        id_cliente = int(input('Id do cliente que realizou a locação: '))
                        quilometragem_rodada = float(input('Quilometragem rodada durante a locação: '))

                        self.liberar_Veiculo(renavam, id_cliente, quilometragem_rodada)

                    except ValueError:
                        print('Erro ao liberar o veículo. Certifique-se das entradas.')
                case 6:
                    try:
                        id_cliente = int(input('Id do cliente para cancelar a reserva: '))
                        self.cancelar_reserva(id_cliente)
                    except ValueError as error:
                        print(f'Error:{error}. Revise o codigo do cliente.')
                        
                case 7:
                    self.listar_Veiculos()
                case 8:
                    self.salvar_dados()
                case 9:
                    self.ler_dados()
                case 10:
                    print('Saindo do sistema...')
                    break
                case _:
                    print('Comando incorreto ou não encontrado.')



if __name__ == "__main__":
    sistema = GerenciadordeReservas()
    sistema.menu()



