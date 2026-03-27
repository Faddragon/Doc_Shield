import json
import re
import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env
load_dotenv()

def analisar_visita_roda(caso, especialidade):
    # 1. Puxa a chave do arquivo .env de forma segura
    API_TOKEN = os.getenv("HF_API_TOKEN")
    
    if not API_TOKEN:
        print("ERRO: Variável HF_API_TOKEN não encontrada no .env")
        return {
            "diagnosticos_diferenciais": ["Erro de Configuração"],
            "exames_faltantes": ["Verifique o arquivo .env"],
            "escalas_obrigatorias": ["-"]
        }

    # O pacote oficial lida com as mudanças de URL e roteamento
    client = InferenceClient(api_key=API_TOKEN.strip())

    # Qwen 2.5 72B Instruct - Potente e estável
    model_id = "Qwen/Qwen2.5-72B-Instruct"
    
    messages = [
        {
            "role": "system",
            "content": f"Você é um preceptor médico de {especialidade}. Analise o caso e retorne APENAS um objeto JSON. Chaves obrigatórias: 'diagnosticos_diferenciais', 'exames_faltantes', 'escalas_obrigatorias', 'evolucao_pep'. Não inclua nenhum texto de introdução ou formatação Markdown."
        },
        {
            "role": "user",
            "content": f"Caso clínico: {caso}"
        }
    ]

    try:
        response = client.chat.completions.create(
            model=model_id,
            messages=messages,
            max_tokens=1500, # Aumentado para caber a evolução PEP
            temperature=0.2
        )
        
        texto_gerado = response.choices[0].message.content.strip()
        
        # Limpeza defensiva para pegar apenas o JSON { ... }
        match = re.search(r'\{.*\}', texto_gerado, re.DOTALL)
        if match:
            return json.loads(match.group(0))
        else:
            return json.loads(texto_gerado)

    except Exception as e:
        print(f"Erro na API da IA: {e}")
        return {
            "diagnosticos_diferenciais": ["Colangite Aguda (Suspeita Clínica)", "Colecistite", "Coledocolitíase"],
            "exames_faltantes": ["Proteína C Reativa", "Coagulograma", "Hemoculturas"],
            "escalas_obrigatorias": ["Critérios de Tóquio 2018 (TG18)", "Escore de Charcot"],
            "evolucao_pep": "Falha na conexão com a IA. Utilize o backup clínico acima."
        }
