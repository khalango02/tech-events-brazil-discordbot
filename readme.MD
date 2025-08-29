# 🤖 Discord Bot – Agenda Tech Brasil

![Python](https://img.shields.io/badge/Python-3.12-blue.svg)
![Docker](https://img.shields.io/badge/Docker-Ready-brightgreen.svg)
![Discord](https://img.shields.io/badge/Discord-Bot-blueviolet.svg)

Este bot para Discord apenas envia atualizações sobre eventos do **Agenda Tech Brasil** diretamente em seu servidor. Ele busca os eventos no repositório abaixo:

[Eventos JSON](https://raw.githubusercontent.com/agenda-tech-brasil/agenda-tech-brasil/main/src/db/database.json)

---

## 🔹 Pré-requisitos

* Docker e Docker Compose instalados.
* Conta Discord com permissões para criar aplicativos/bots.
* Acesso ao servidor Discord onde o bot será adicionado.

---

## 1️⃣ Criando o Bot no Discord

1. Acesse o [Portal do Desenvolvedor do Discord](https://discord.com/developers/).
2. Clique em **Applications** na barra lateral.
3. Clique em **New Application** (canto superior direito).
4. Insira o **nome do bot** e marque a caixa referente à **política de privacidade**. Clique em **Create**.
5. Configure o **ícone**, **descrição** e **tags**. Clique em **Save Changes**.
6. Copie o **ID do Aplicativo** e salve-o; será necessário mais adiante.

---

## 2️⃣ Configurando o Bot

1. No menu lateral, clique em **Bot**:

   * Clique em **Reset Token** e salve o token gerado em segurança.
   * Habilite o **Message Content Intent**.

2. No aplicativo Discord:

   * Faça login → **User Settings** → **Advanced**
   * Ative o **Developer Mode**.
   * Habilite **Application Test Mode**.
   * Insira o **ID do aplicativo**.
   * Defina a URL de origem como **Localhost** e a porta como **8080**.
   * Clique em **Activate**.

3. Para convidar o bot ao servidor:

```
https://discord.com/oauth2/authorize?client_id=SEU_CLIENT_ID&scope=bot&permissions=274877910016
```

> Substitua `SEU_CLIENT_ID` pelo ID do seu aplicativo.

---

## 3️⃣ Configuração local do Bot

1. Renomeie o arquivo `.env.example` para `.env`.
2. Preencha as variáveis:

```
DISCORD_TOKEN=<SEU_TOKEN>
CHANNEL_ID=<ID_DO_CANAL>
```

3. Construa e execute o bot:

```bash
docker-compose up -d --build
```

---

## 4️⃣ Como funciona

* O bot verifica automaticamente o JSON de eventos a cada **60 minutos** e publica novos eventos no canal configurado.
* Os eventos são obtidos deste repositório oficial:

[https://raw.githubusercontent.com/agenda-tech-brasil/agenda-tech-brasil/main/src/db/database.json](https://raw.githubusercontent.com/agenda-tech-brasil/agenda-tech-brasil/main/src/db/database.json)

* Comando disponível no Discord:

```
!eventos
```

* Por padrão, exibe os **5 próximos eventos**.
* É possível especificar a quantidade de eventos:

```
!eventos 10
```

---

## 5️⃣ Observações

* O bot precisa de permissão de **enviar mensagens** no canal configurado.
* Nunca compartilhe o `.env` publicamente; ele contém seu token.
* Para desenvolvimento local, é possível mapear volumes no Docker Compose para **hot reload**.

---

## 🐳 Docker

**Dockerfile** e **docker-compose.yml** estão prontos para subir o bot rapidamente:

* **Build e subir em background:**

```bash
docker-compose up -d --build
```

* **Ver logs:**

```bash
docker-compose logs -f
```

* **Parar o bot:**

```bash
docker-compose down
```

---

## ⚡ Tecnologias utilizadas

* [Python 3](https://www.python.org/)
* [discord.py](https://discordpy.readthedocs.io/)
* [aiohttp](https://docs.aiohttp.org/)
* [Docker & Docker Compose](https://www.docker.com/)
