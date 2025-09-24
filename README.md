# Desafio MBA Engenharia de Software com IA - Full Cycle

Este projeto implementa um sistema de chat que utiliza a técnica de Retrieval-Augmented Generation (RAG) para responder perguntas com base no conteúdo de um documento PDF. O sistema utiliza um banco de dados PostgreSQL com a extensão pgvector para armazenar os embeddings do documento e uma interface de chat para interação com o usuário.

## Pré-requisitos

- Docker e Docker Compose
- Python 3.11+
- `pip` (gerenciador de pacotes do Python)

## Configuração do Ambiente

1. **Clone o repositório:**

   ```bash
   git clone https://github.com/cotriml/rag-langchain-example
   cd rag-langchain-example
   ```

2. **Crie e ative um ambiente virtual:**

   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. **Instale as dependências:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure as variáveis de ambiente:**

   Copie o arquivo de exemplo `.env.example` para um novo arquivo chamado `.env`:

   ```bash
   cp .env.example .env
   ```

   Abra o arquivo `.env` e adicione sua chave da API da OpenAI no campo `OPENAI_API_KEY`.

5. **Inicie o banco de dados PostgreSQL:**

   Utilize o Docker Compose para iniciar o contêiner do PostgreSQL com a extensão pgvector:

   ```bash
   docker-compose up -d
   ```

## Executando a Aplicação

1. **Ingestão dos Dados:**

   O primeiro passo é processar o documento PDF e armazenar os embeddings no banco de dados. Para isso, execute o script `ingest.py`:

   ```bash
   python src/ingest.py
   ```

2. **Iniciando o Chat:**

   Após a ingestão dos dados, você pode iniciar o chat para fazer perguntas sobre o conteúdo do documento. Execute o script `chat.py`:

   ```bash
   python src/chat.py
   ```

   O programa irá solicitar a sua pergunta. Digite a pergunta e pressione Enter para obter a resposta.

   **Exemplo de Interação:**

   ```
   User: Qual o tema principal do documento?
   IA: O tema principal do documento é...
   ```

## Parando a Aplicação

Para parar o contêiner do PostgreSQL, utilize o seguinte comando:

```bash
docker-compose down
```
