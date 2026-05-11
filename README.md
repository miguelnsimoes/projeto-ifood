# 🍪 iFood Status Monitor & Discord Notifier

Este projeto é uma ferramenta de automação desenvolvida em **Python** para monitorar em tempo real o status de funcionamento de um restaurante no iFood. O sistema utiliza técnicas de Web Scraping para verificar se a loja está aberta ou fechada e envia notificações automáticas para um servidor do **Discord** via Webhooks.

> 💡 **Caso de Uso:** Ideal para acompanhar restaurantes que abrem em horários irregulares, garantindo que você não perca a oportunidade de fazer seu pedido assim que a loja abrir.

## 🚀 Funcionalidades

* **Monitoramento em Tempo Real:** O script verifica o status da loja em intervalos de 60 segundos.
* **Web Scraping Robusto:** Utiliza **Selenium** (em modo headless) para lidar com o conteúdo dinâmico do iFood e **BeautifulSoup** para o parsing do HTML.
* **Notificações Instantâneas:** Integração com **Discord Webhooks** para alertas imediatos de "Loja Aberta" ou "Loja Fechada".
* **Tratamento de Exceções:** Lógica implementada para lidar com erros de conexão ou mudanças na estrutura da página sem interromper o loop de monitoramento.

## 🛠️ Tecnologias Utilizadas

* **Python 3**
* **Selenium:** Automação do navegador para carregar elementos dinâmicos (JavaScript).
* **BeautifulSoup4:** Extração de dados específicos do DOM da página.
* **Requests:** Comunicação com a API de Webhooks do Discord.
* **Python-dotenv:** Gestão segura de URLs e chaves através de variáveis de ambiente.

## 📂 Estrutura do Código

O script principal realiza as seguintes etapas:
1.  **get_status_accurate():** Inicializa um driver Chrome headless, acessa a URL do restaurante e identifica a tag de status (`merchant-banner__status-title`).
2.  **send_discord_message():** Envia o alerta formatado para o Discord.
3.  **Main Loop:** Gerencia o estado anterior e atual para evitar notificações repetidas, enviando mensagens apenas quando ocorre uma mudança de status.

## 🚀 Como Executar

1.  **Configurar o Webdriver:**
    Certifique-se de ter o `chromedriver` compatível com a sua versão do Chrome no diretório do projeto.

2.  **Instalar Dependências:**
    ```bash
    pip install selenium beautifulsoup4 requests python-dotenv
    ```

3.  **Variáveis de Ambiente:**
    Crie um arquivo `.env` na raiz do projeto:
    ```env
    RESTAURANTE_URL="url_do_restaurante_no_ifood"
    DISCORD_WEBHOOK="url_do_seu_webhook_no_discord"
    ```

4.  **Iniciar:**
    ```bash
    python monitor.py
    ```

---
Desenvolvido por **Miguel Nazário Simões**
