# API de Gerenciamento de Usuários

## 1. Nome

**API Connect**

## 2. Objetivo da API

A API Connect é uma aplicação desenvolvida para praticar a criação e organização de uma API REST utilizando Flask.

O objetivo principal é permitir o gerenciamento de usuários por meio de operações básicas, como criação, consulta, atualização e exclusão.

O projeto também foi desenvolvido pensando em uma estrutura organizada, separando as responsabilidade entre **Controllers, Services e Repositories**. A comunicação com a API é feita utilizando JSON.

Neste momento, os dados são mantidos em memória, sem a utilização de um banco de dados. Isso facilita os testes e mantém o projeto focado na construção da estrutura da API.

---

## 3. Tecnologias utilizadas

* **Python** — linguagem utilizada no desenvolvimento.
* **Flask** — framework utilizado para criação da API e gerenciamento das rotas.
* **JSON** — formato utilizado na comunicação entre cliente e servidor.
* **Postman** — utilizado para realizar testes e enviar requisições para a API.
* **Git e GitHub** — utilizados para controle de versão e armazenamento do projeto.

---

## 4. Estrutura do projeto

A aplicação foi organizada em algumas camadas para facilitar a manutenção:

```text
Controller
    ↓
Service
    ↓
Repository
```

O **Controller** recebe as requisições e retorna as respostas.

O **Service** concentra a lógica da aplicação.

O **Repository** é responsável pelo acesso e manipulação dos dados.

Também existe uma camada de **Middleware**, responsável por verificações gerais das requisições, como a validação do conteúdo JSON.

---

## 5. Executando o projeto localmente

### 5.1 Pré-requisitos

Antes de executar a aplicação, é necessário ter instalado:

* Python 3.x
* Git
* Pip

### 5.2 Clonar o projeto

No terminal, execute:

```bash
git clone <URL_DO_REPOSITORIO>
```

Depois, entre na pasta do projeto:

```bash
cd <NOME_DO_PROJETO>
```

### 5.3 Criar o ambiente virtual

No Windows:

```bash
python -m venv venv
```

Ative o ambiente virtual:

```bash
venv\Scripts\activate
```

### 5.4 Instalar as dependências

Com o ambiente virtual ativado:

```bash
pip install -r requirements.txt
```

### 5.5 Executar a aplicação

Inicie o servidor Flask:

```bash
flask run
```

Por padrão, a aplicação ficará disponível em:

```text
http://127.0.0.1:5000
```

A partir desse momento, as requisições podem ser realizdas pelo Postman ou por outra ferramenta capaz de consumir APIs HTTP.

---

# 6. Endpoints

A API possui os seguintes endpoints relacionados ao gerenciamento de usuários.

| Método | Endpoint      | Objetivo                           |
| ------ | ------------- | ---------------------------------- |
| GET    | `/users`      | Retorna todos os usuários          |
| GET    | `/users/<id>` | Retorna um usuário específico      |
| POST   | `/users`      | Cria um novo usuário               |
| PATCH  | `/users/<id>` | Atualiza informações de um usuário |
| DELETE | `/users/<id>` | Remove um usuário                  |

---

## 6.1 Listar usuários

**GET `/users`**

Retorna a lista de usuários cadastrados.

### Exemplo de requisição

```http
GET /users
```

### Exemplo de resposta

```json
[
    {
        "id": 1,
        "name": "Lucas",
        "email": "lucas@email.com"
    },
    {
        "id": 2,
        "name": "João",
        "email": "joao@email.com"
    }
]
```

**Status:** `200 OK`

---

## 6.2 Buscar usuário por ID

**GET `/users/<id>`**

Busca um usuário específico utilizando seu ID.

### Exemplo

```http
GET /users/1
```

### Resposta

```json
{
    "id": 1,
    "name": "Lucas",
    "email": "lucas@email.com"
}
```

**Status:** `200 OK`

Caso o usuário não exista:

```json
{
    "erro": "Usuário não encontrado"
}
```

**Status:** `404 Not Found`

---

## 6.3 Criar usuário

**POST `/users`**

Cria um novo usuário.

### Corpo da requisição

```json
{
    "name": "Lucas",
    "email": "lucas@email.com"
}
```

### Resposta

```json
{
    "id": 1,
    "name": "Lucas",
    "email": "lucas@email.com"
}
```

**Status:** `201 Created`

A API também verifica se os campos obrigatórios foram enviados e se não possuem conteúdo vazio.

---

## 6.4 Atualizar usuário

**PATCH `/users/<id>`**

Atualiza informações de um usuário existente.

Como o método utilizado é `PATCH`, não é necessário enviar todos os campos do usuário. Apenas os campos que precisam ser alterados podem ser enviados.

### Exemplo

```http
PATCH /users/1
```

```json
{
    "email": "novoemail@email.com"
}
```

### Resposta

```json
{
    "id": 1,
    "name": "Lucas",
    "email": "novoemail@email.com"
}
```

**Status:** `200 OK`

Caso o usuário não exista:

```json
{
    "erro": "Usuário não encontrado"
}
```

**Status:** `404 Not Found`

---

## 6.5 Deletar usuário

**DELETE `/users/<id>`**

Remove um usuário pelo seu ID.

### Exemplo

```http
DELETE /users/1
```

### Resposta

```json
{
    "OK": "Usuário deletado"
}
```

**Status:** `200 OK`

Caso o usuário não exista:

```json
{
    "erro": "Usuário não encontrado"
}
```

**Status:** `404 Not Found`

---

## 7. Tratamento de erros

A API utiliza códigos de status HTTP para indicar o resultado de cada requisição.

| Código | Significado                               |
| ------ | ----------------------------------------- |
| `200`  | Requisição realizada com sucesso          |
| `201`  | Recurso criado com sucesso                |
| `400`  | Dados enviados pelo cliente são inválidos |
| `404`  | Usuário não encontrado                    |
| `500`  | Erro interno da aplicação                 |

As mensagens de erro são retornadas em JSON para manter o mesmo padrão de comunicação utilizado pelo restante da API.

---

## 8. Observação

Este projeto foi desenvolvido como um MVP com foco na prática de desenvolvimento de APIs REST, organização do código e comunicação utilizando HTTP e JSON.

Por enquanto, os usuários são armazenados em memória. Em uma próxima etapa, o projeto pode evoluir para utilizar um banco de dados e incluir recursos como autenticação, autorização e validações mais completas.
