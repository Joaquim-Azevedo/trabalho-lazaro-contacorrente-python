from ContaCorrente import ContaCorrente

def obter_valor_input(mensagem):
    while True:
        try:
            valor = float(input(mensagem))
            return valor
        except ValueError:
            print("ERRO: Por favor, insira um valor válido.")

#-------------------------------------------------------------

def main():
    conta = ContaCorrente()
    while True:
        menu="""
    ---------------------------
    M E N U   P R I N C I P A L
    ---------------------------
      1)  D E P O S I T O
      2)  S A Q U E
      3)  E X T R A T O
      4)  S A L D O
      5)  S A I R     
    ---------------------------  """
        print(menu)
        opcao = input("Digite uma opcao: ")

        if opcao == "1":
            valor = obter_valor_input("Digite o valor a ser depositado: R$ ")
            conta.deposito(valor)
        elif opcao == "2":
            valor = obter_valor_input("Digite o valor a ser sacado: R$ ")
            conta.saque(valor)
        elif opcao == "3":
            conta.extrato()
        elif opcao == "4":
            conta.exibir_saldo()
        elif opcao == "5":
            break
        else:
            print("Opcao inválida!")
#----
if __name__ == "__main__":
    main()