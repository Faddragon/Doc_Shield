def analisar_visita_roda(caso, especialidade):
    """
    Mock logic simulating an LLM or specific API call.
    Returns a dictionary with diagnoses, missing exams, and mandatory scales.
    """
    return {
        "diagnosticos_diferenciais": [
            "Pneumonia Adquirida na Comunidade",
            "Tromboembolismo Pulmonar",
            "Insuficiência Cardíaca Descompensada",
            "Diagnóstico de exclusão para " + especialidade
        ],
        "exames_faltantes": [
            "D-Dímero",
            "Troponina I",
            "Gasometria Arterial",
            "Tomografia de Tórax"
        ],
        "escalas_obrigatorias": [
            "Escore de Wells",
            "qSOFA",
            "CURB-65"
        ]
    }
