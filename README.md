# Modelagem UML e aplicação dos padrões Factory Method e Strategy
## Sobre o projeto

Este projeto consiste no desenvolvimento de um **Sistema de Notificações** utilizando a linguagem Python, com o objetivo de aplicar conceitos de Programação Orientada a Objetos (POO), modelagem UML e padrões de projeto (*Design Patterns*).

O sistema permite simular o envio de notificações por diferentes canais, como **E-mail, SMS e Push**, utilizando os padrões Factory Method e Strategy para organizar a criação e o comportamento dos mecanismos de envio.

## Objetivos

- Aplicar conceitos de Programação Orientada a Objetos.
- Desenvolver a modelagem do sistema utilizando diagramas UML.
- Implementar diferentes formas de envio de notificações.
- Aplicar padrões de projeto para melhorar a organização e a reutilização do código.
- Demonstrar a utilização dos padrões Factory Method e Strategy na prática.

## Padrões de Projeto utilizados

### 1. Factory Method – Padrão Criacional

Utilizado para separar a criação dos objetos responsáveis pelo envio das notificações.

Cada canal possui sua própria fábrica, responsável por criar o mecanismo de envio correspondente:

- `EmailSenderFactory`
- `SmsSenderFactory`
- `PushSenderFactory`

Essa abordagem facilita a criação de novos canais de notificação sem concentrar toda a lógica em uma única classe.

### 2. Strategy – Padrão Comportamental

Utilizado para permitir diferentes estratégias de envio de notificações.

Cada canal possui sua própria implementação do método `send()`, possibilitando alternar o comportamento de envio conforme a necessidade do sistema.

As estratégias implementadas são:

- `EmailSender`
- `SmsSender`
- `PushSender`

## Tecnologias utilizadas

- Python 3
- Programação Orientada a Objetos (POO)
- UML (Linguagem de Modelagem Unificada)
- Design Patterns
- Git e GitHub

## Estrutura do projeto

```text
Trabalho-Pratico-Padroes-UML/
│
├── README.md
└── main.py
```

## Como executar o projeto

**1. Clone o repositório:**

```bash
git clone https://github.com/icarovess/Trabalho-Pratico-Padroes-UML.git
```

**2. Entre na pasta do projeto:**

```bash
cd Trabalho-Pratico-Padroes-UML
```

**3. Execute o arquivo principal:**

```bash
python main.py
```

Não é necessário instalar bibliotecas externas para executar a aplicação.

## Funcionamento

Ao executar o programa, o usuário poderá selecionar o canal de notificação desejado:

- E-mail;
- SMS;
- Push.

O sistema utiliza a fábrica correspondente para criar o mecanismo de envio e aplica a estratégia adequada para realizar a operação.

**Observação:** os envios são simulados no terminal, não havendo integração real com serviços externos de e-mail, SMS ou notificações Push.

## Autor

Desenvolvido como atividade acadêmica para a disciplina de Análise e Projeto de Sistemas I, com foco em modelagem UML e aplicação de padrões de projeto.

**Projeto:** Trabalho Prático – AP2  
**Linguagem:** Python
