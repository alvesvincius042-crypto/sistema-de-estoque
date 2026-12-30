# Sistema de Estoque

Aplicação desktop para controlar produtos em estoque, feita em Python com interface Tkinter e banco de dados MySQL.

![Tela do Sistema de Estoque](docs/tela.png)

## Funcionalidades

- Cadastrar, listar, editar e excluir produtos.
- Buscar produtos pelo nome.
- Validar os dados antes de salvar, com preços no formato brasileiro (`1.500,50`).
- Confirmar antes de excluir e avisar quando há erro no banco.

## Tecnologias

- Python 3
- Tkinter
- MySQL
- unittest

## Como executar

1. Tenha o Python 3 e o MySQL instalados, com o MySQL ligado.
2. Instale a dependência:

   ```
   pip install -r requirements.txt
   ```

3. Execute o arquivo `schema.sql` no MySQL (pelo phpMyAdmin ou MySQL Workbench, por exemplo) para criar o banco e a tabela.
4. Copie `config.exemplo.ini` com o nome `config.ini` e preencha os dados da sua conexão.
5. Inicie o programa:

   ```
   python main.py
   ```

## Testes

```
python -m unittest
```

Os testes cobrem a validação dos dados e não precisam do MySQL.

## Estrutura

| Arquivo | Função |
|---|---|
| `main.py` | Interface gráfica |
| `banco.py` | Conexão e comandos SQL |
| `validacao.py` | Validação e formatação dos dados |
| `schema.sql` | Criação do banco e da tabela |
| `tests/` | Testes automatizados |

## O que pratiquei

- Operações de CRUD com SQL e consultas parametrizadas, que evitam SQL injection.
- Separação entre interface, banco e validação.
- Tratamento de erros e testes automatizados.
- Uso de `Decimal` para valores em dinheiro.

## Próximos passos

- Registrar entradas e saídas de produtos.
- Avisar quando o estoque estiver baixo.
