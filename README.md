# Sistema Bancário em Python

Projeto educacional de um sistema bancário executado pelo terminal.

## Funcionalidades

* Cadastro e listagem de usuários, sem duplicação de CPF.
* Criação e listagem de contas vinculadas a usuários.
* Depósitos, saques e consulta de extrato por conta.
* Limite de R$ 500 por saque e até três saques por conta durante a execução.

## Como executar

Com Python 3.8 ou superior instalado, execute no diretório do projeto:

```bash
python main.py
```

Utilize o menu para cadastrar um usuário, criar uma conta e realizar as operações.

## Observações

Os dados são armazenados apenas em memória e são perdidos ao encerrar o programa. O projeto não possui autenticação nem validação dos dígitos verificadores do CPF. Utilize dados fictícios nos testes.