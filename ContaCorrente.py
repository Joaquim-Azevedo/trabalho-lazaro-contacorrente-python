from datetime import datetime
import time

data = datetime

class ContaCorrente:
    def __init__(self):
        self.saldo = 0
        self.extratocc = []
    #----------------------------------------------------
    def deposito(self, valor):
        data_atual = datetime.now().strftime('%d/%m/%y - %H:%M:%S')
        self.saldo += valor
        self.extratocc.append(f"{data_atual} - Deposito efetuado no valor de R$ {valor:.2f}")
    # ----------------------------------------------------
    def saque(self, valor):
        data_atual = datetime.now().strftime('%d/%m/%y - %H:%M:%S')
        if self.saldo >= valor:
            self.saldo -= valor
            self.extratocc.append(f"{data_atual} - Saque efetuado no valor de R$ {valor:.2f}")
        else:
            print("\nSaldo insuficiente para saque.")
            print(f"Seu saldo é de R$ {self.saldo}")
    # ----------------------------------------------------
    def extrato(self):
        print("\nExtrato da conta corrente:")
        print("---------------------------------------------------------------")
        for transacao in self.extratocc:
            print(transacao)
        print("---------------------------------------------------------------")
        print("Saldo atual: R$", self.saldo)
        print("------------------------")
        time.sleep(2.0)
    # ----------------------------------------------------
    def exibir_saldo(self):
        print(f"\nSaldo: R$ {self.saldo:.2f}")
        print("------------")