import requests
import time
from datetime import datetime

# Configurações
URL = "https://webhook.site/26a986cb-a378-4fcb-b3c4-e622922ef515"
INTERVALO = 5 * 60  # 5 minutos convertidos em segundos

def executar_requisicao():
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Iniciando monitoramento...")
    
    while True:
        try:
            # Realiza a requisição GET
            response = requests.get(URL)
            
            # Verifica se deu tudo certo (Status 200)
            if response.status_code == 200:
                print(f"[{datetime.now().strftime('%H:%M:%S')}] Sucesso! Webhook acionado.")
            else:
                print(f"[{datetime.now().strftime('%H:%M:%S')}] Erro: Recebido status {response.status_code}")
                
        except Exception as e:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] Ocorreu uma falha na conexão: {e}")

        # Aguarda os 5 minutos
        time.sleep(INTERVALO)

if __name__ == "__main__":
    executar_requisicao()
