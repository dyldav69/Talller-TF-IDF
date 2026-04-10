import numpy as np
import math

documents = [
"La Institución podrá ofrecer programas académicos en todos los niveles formales de la educación superior establecidos por la ley técnico profesional tecnológico profesional universitario especialización maestría y doctorado",
"PARÁGRAFO 2 Los programas académicos deberán ser correspondientes con los lineamientos establecidos en el Proyecto Educativo Institucional la Política Curricular y demás normas expedidas por el Consejo Superior en la materia",
"De conformidad con lo que establezca la ley la unidad de trabajo académico en la Institución es el crédito académico el cual representa el tiempo estimado que un estudiante requiere para alcanzar los resultados de aprendizaje",
"El número de créditos de un programa académico y de los espacios formativos que lo integren será el definido por el Consejo Superior en consideración a las recomendaciones hechas por el Consejo Académico",
"El número de créditos académicos de una actividad en el plan de estudios será el resultado de dividir entre 48 el total de horas que el estudiante debe emplear",
"En el ejercicio de su autonomía y conforme a las características del programa la Institución distinguirá entre créditos académicos obligatorios y electivos",
"El Consejo Académico definirá los calendarios académicos de acuerdo con la periodicidad aprobada por el Ministerio de Educación Nacional",
"Cada periodo académico tendrá una duración definida en semanas conforme lo reglamente el Consejo Académico",
"PARÁGRAFO El Consejo de Facultad presenta al Consejo Académico los puntajes mínimos de Pruebas Saber 11 requeridos para el ingreso",
"PARÁGRAFO 1 Cuando los aspirantes al programa de doctorado hayan realizado estudios de maestría en instituciones extranjeras deberán aportar convalidación del Ministerio de Educación Nacional"
]

def calcular_tf(palabra, documento):
    palabras = documento.lower().split()
    return palabras.count(palabra) / len(palabras)

def calcular_idf(palabra, documentos):
    N = len(documentos)
    df = sum(1 for doc in documentos if palabra in doc.lower())
    if df == 0:
        return 0
    return math.log(N / df)

def calcular_score(consulta, documento, documentos):
    score = 0
    for palabra in consulta:
        tf = calcular_tf(palabra, documento)
        idf = calcular_idf(palabra, documentos)
        score += tf * idf
    return score

consulta = ["créditos", "académicos"]
#consulta = ["Consejo", "Académico"]
#consulta = ["doctorado", "convalidación"]


resultados = []

for i, doc in enumerate(documents):
    score = calcular_score(consulta, doc, documents)
    resultados.append((i + 1, score, doc))

resultados.sort(key=lambda x: x[1], reverse=True)

for pos, (doc_id, score, doc) in enumerate(resultados, 1):
    print(f"{pos}. Documento {doc_id} - Score: {score:.4f}")
    print(doc)
    print()

    