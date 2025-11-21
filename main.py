import requests
from bs4 import BeautifulSoup
import time
from dotenv import load_dotenv
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service 

load_dotenv()

RESTAURANTE_URL = os.getenv("RESTAURANTE_URL")
DISCORD_WEBHOOK = os.getenv("DISCORD_WEBHOOK")

def send_discord_message(message):
    data = {"content": message}
    requests.post(DISCORD_WEBHOOK, json=data)
 
def get_status_accurate(): 
    driver_path = "./chromedriver"
    service = Service(driver_path) 
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")


    try:
        driver = webdriver.Chrome(service=service, options=chrome_options) 
        driver.get(RESTAURANTE_URL)
        print("URL carregada. Esperando pelo elemento")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".merchant-banner__status-title, .merchant-info"))
        )

        soup = BeautifulSoup(driver.page_source, "html.parser")
        driver.quit() 

        closed_tag = soup.find("h2", class_= "merchant-banner__status-title")

        if closed_tag and "loja fechada" in closed_tag.text.strip().lower():
            status_text = closed_tag.text.strip().lower()
            print(f"Status lido do iFood: {status_text}")
            return "closed"
            
        else:
            print("Status lido do iFood: TAG de fechado não encontrada. Assumindo ABERTA.")
            return "open"
            
    except Exception as e:
        print(f"ERRO NA FUNÇÃO get_status_accurate: {e}")
        try:
            driver.quit()
        except:
            pass
        return "unknown"


last_status = None
print("Monitorando")

while True:
    try:
        status = get_status_accurate() 

        if status == "unknown":
            print("Status desconhecido, tentando novamente...")

        if last_status is None:
            last_status = status 

        if status != last_status:
            if status == "open":
                send_discord_message("**A Baudelaire Cookies ABRIU!** 🍪 Corre fazer o pedido!!!")
            elif status == "closed":
                send_discord_message("A Baudelaire fechou ;( tu moscou parceiro")
            last_status = status
            
    except Exception as e:
        print(f"Erro no loop principal: {e}")
    
    time.sleep(60)