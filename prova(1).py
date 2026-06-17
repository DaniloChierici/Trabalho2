from datetime import date, timedelta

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

    def __init__(self, codigo_re, tipo_Veiculo, preco_diaria: float, status):
       
        self.codigo_re = codigo_re
        self.tipo_Veiculo = tipo_Veiculo
        self.preco_diaria = preco_diaria
        self.status = status
       
        Veiculo.Veiculos[codigo_re] = {
            'Tipo do Veiculo': self.tipo_Veiculo,
            'Preço diaria': self.preco_diaria,
            'Status': 'disponivel' if self.status != 'ocupado' else 'ocupado'
        }
    
    def __str__(self):
       
        return f'Numero Veiculo: {self.codigo_re}, Tipo do Veiculo: {self.tipo_Veiculo}, Preco diaria: {self.preco_diaria}, Status: {self.status}'

    def ocupar(self):
       
        self.status = 'ocupado'

    def liberar(self):
       
        self.status = 'disponivel'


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
    
    
    def adicionar_Veiculo(self, codigo_re, tipo_Veiculo, preco_diaria: float):
       
        if codigo_re in [q.codigo_re for q in self.Veiculos]:
            print('O Veiculo já está registrado no sistema.')
            return
        Veiculo = Veiculo(codigo_re, tipo_Veiculo, preco_diaria, 'disponivel')
        self.Veiculos.append(Veiculo)
        print(f'Veiculo {codigo_re} adicionado com sucesso!')
        return Veiculo

    def adicionar_cliente(self, nome, endereco, cpf, codigo,idade):
        
        if codigo in [c.codigo for c in self.clientes]:
            print('O cliente ID já está cadastrado')
            return
        
        hospede = Cliente(nome, endereco, cpf, codigo)
        self.clientes.append(hospede)
        print(f'Cliente {nome} cadastrado com sucesso!')
        return hospede
    
    def listar_Veiculos(self):
        
        if self.Veiculos:
            print('Veiculos do Hotel:')
            for Veiculo in self.Veiculos:
                print(Veiculo)
        else:
            print('Nenhum Veiculo encontrado.')

    def reservar_Veiculo(self, codigo_re, id_cliente, dias: int):
        
        Veiculo = next((q for q in self.Veiculos if q.codigo_re == codigo_re), None)
       
        if not Veiculo:
            print('Nenhum Veiculo encontrado.')
            return
       
        hospede = next((h for h in self.clientes if h.codigo == id_cliente), None)
        
        if not hospede:
            print('Nenhum hospede encontrado.')
            return

        hospede.dias_estadias = dias        
        reserva = Reserva(hospede, Veiculo, date.today(), dias)

        if Veiculo.status == 'disponivel':
            
            Veiculo.ocupar()
            print(f"Reserva feita para {hospede.nome} no Veiculo {Veiculo.codigo_re}!")
            self.reservas.append(reserva)
            hospede.historico_reservas.append(reserva)
            return reserva
  
        else:
            print('O Veiculo já está ocupado...')

    @staticmethod
    def pagamento(preco_estadia, dias_estadias):
        
        preco = preco_estadia * dias_estadias
        return preco

    def buscar_cliente(self,id_cliente):
      
        return next((h for h in self.clientes if h.codigo ==id_cliente),None)
    
    def buscar_Veiculo(self,codigo_re):
       
        return next((q for q in self.Veiculos if q.codigo_re == codigo_re),None)
    
    def liberar_Veiculo(self, codigo_re, id_cliente):
        
        Veiculo = self.buscar_Veiculo(codigo_re)
        if not Veiculo:
            print('Nenhum Veiculo encontrado')
            return
        
        hospede = self.buscar_cliente(id_cliente)

        if not hospede:
            print('Hospede não encontrado.')
            return

        if Veiculo.status == 'ocupado':
            pagar_estadia = self.pagamento(Veiculo.preco_diaria, hospede.dias_estadias)
            Veiculo.liberar()
            print(f"Veiculo {Veiculo.codigo_re} liberado. Valor total a pagar: R$ {pagar_estadia:.2f}")
        else:
            print("O Veiculo já está disponível.")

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
                        numero = int(input('Digite o numero do Veiculo: '))
                        print('Tipos de Veiculos disponiveis: ')
                        for Veiculo in tipos_Veiculos:
                            print(Veiculo) 
                        Veiculo_escolha = input(f'Escolha o tipo do Veiculo {numero}: ').capitalize()
                        if Veiculo_escolha not in tipos_Veiculos:
                            print("Por favor, insira um Veiculo válido. Veiculos disponiveis: Single, Double,Suite")
                            continue
                        preco_diaria = float(input(f'Preço diario do Veiculo {numero}:'))
                        self.adicionar_Veiculo(numero,Veiculo_escolha,preco_diaria)
                    except ValueError:
                        print('Error, certifique-se  de que as entradas para o Veiculo estão validas')
                case 2:
                    try:
                        nome = input('Nome do cliente: ')
                        endereco = input('Telefone para o contato: ')
                        cpf = input('Email para o contato: ')
                        id_cliente = int(input('Id do cliente: '))
                        self.adicionar_cliente(nome,endereco,cpf,id_cliente)
                    except ValueError:
                        print('Error, certique-se de que as entradas do cliente são válidas.')

                case 3:
                    self.informacoes_clientes()
                case 4:
                    try:
                        codigo_re = int(input('Numero do Veiculo para a reserva: '))
                        id_cliente = int(input('Id do cliente: '))
                        dias = int(input('Dias para a hospedagem: '))
                        self.reservar_Veiculo(codigo_re,id_cliente,dias)
                    except ValueError:
                        print('Erro ao reservar o Veiculo. Certifique-se de que as entradas para a reserva são válidas.')
                case 5:
                    try:
                        codigo_re = int(input('Numero do Veiculo que foi reservado: '))
                        id_cliente = int(input('Id do cliente que realizou a reserva: '))
                        self.liberar_Veiculo(codigo_re,id_cliente)
                    except ValueError:
                        print('Erro ao liberar o Veiculo. Certifique-se das entradas.')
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



