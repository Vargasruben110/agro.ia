# models/agro_llm.py
from transformers import pipeline

# Cargamos un modelo pequeño de QA (pregunta-respuesta)
# Este modelo es genérico; más adelante lo afinaremos con datos agrícolas
def load_agro_model():
    print("Cargando modelo de IA agronómica...")
    qa_pipeline = pipeline("question-answering", model="deepset/tinyroberta-squad2")
    return qa_pipeline

# Contexto base de conocimiento agronómico
AGRO_CONTEXT = """
La agricultura sostenible incluye rotación de cultivos, uso eficiente del agua, y control biológico de plagas.
El mildiu en la papa se trata con fungicidas a base de cobre o con variedades resistentes.
El pH ideal del suelo para el maíz está entre 5.8 y 7.0.
El riego por goteo reduce el consumo de agua en un 60% comparado con riego por surcos.
"""

def ask_agro_question(question: str) -> str:
    model = load_agro_model()
    result = model(question=question, context=AGRO_CONTEXT)
    return result["answer"]