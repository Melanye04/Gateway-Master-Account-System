# Sistema de automação de subcontas

Este projeto é uma API de alta performance desenvolvida em **Python (FastAPI)** para gerenciar a criação automatizada de subcontas, integrando relacionamento entre Prestadores e Fornecedores, com foco em segurança (criptografia) e resiliência sob carga.

## Funcionalidades
* **Criação em Massa (Bulk Create):** Endpoint otimizado para processar múltiplas subcontas em uma única transação.
* **Relacionamento Prestador ↔ Subconta:** Estrutura de banco de dados SQL (PostgreSQL) com chaves estrangeiras.
* **Segurança de Dados:** Criptografia de credenciais sensíveis utilizando `cryptography` (Fernet).
* **Ambiente Sandbox:** Preparado para integração com Gateways de pagamento.
* **Stress Test:** Infraestrutura testada para suportar alta concorrência.


## Tecnologias Utilizadas
* **Linguagem:** Python 3.10+
* **Framework:** FastAPI (Assíncrono)
* **Banco de Dados:** PostgreSQL (via Docker)
* **ORM:** SQLAlchemy 2.0 (Async)
* **Migrações:** Alembic
* **Teste de Carga:** Locust
* **Segurança:** Fernet (Symmetric Encryption)


## Como Rodar o Projeto

### 1. Clonar e Instalar Dependências
```bash
pip install -r requirements.txt