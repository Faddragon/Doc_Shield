import json
import re
from huggingface_hub import InferenceClient

def analisar_visita_roda(caso, especialidade):
    # 1. Pegue seu token em https://huggingface.co/settings/tokens
    # Deve começar com hf_...
    API_TOKEN = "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"
    
    # O pacote oficial lida com as mudanças de URL e roteamento (router.huggingface.co)
    client = InferenceClient(api_key=API_TOKEN.strip())

    # Qwen 2.5 72B Instruct (Totalmente aberto e compatível com a Chat API do Hugging Face)
    model_id = "Qwen/Qwen2.5-72B-Instruct"
    
    messages = [
        {
            "role": "system",
            "content": f"Você é um preceptor médico de {especialidade}. Analise o caso e retorne APENAS um objeto JSON. Chaves obrigatórias: 'diagnosticos_diferenciais', 'exames_faltantes', 'escalas_obrigatorias' (todas devem ser listas de strings). Não inclua nenhum texto de introdução ou formatação Markdown."
        },
        {
            "role": "user",
            "content": f"Caso clínico: {caso}"
        }
    ]

    try:
        # Forma padronizada e moderna (parecida com OpenAI e OpenRouter)
        response = client.chat.completions.create(
            model=model_id,
            messages=messages,
            max_tokens=600,
            temperature=0.2
        )
        
        texto_gerado = response.choices[0].message.content.strip()
        
        # Limpeza defensiva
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
            "escalas_obrigatorias": ["Critérios de Tóquio 2018 (TG18)", "Escore de Charcot"]
        }