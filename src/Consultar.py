import os
from owlready2 import *

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PREDEFINED_ONTOLOGIES["http://purl.org/nemo/gufo#"] = os.path.join(BASE_DIR, "owl/gufo.owl")

gufo = get_ontology(os.path.join(BASE_DIR, "owl/gufo.owl")).load()
caminho_ontologia = os.path.join(BASE_DIR, "owl/DMS5_povoada.owl")
onto = get_ontology(caminho_ontologia).load()

print("Executando o raciocinador HermiT...")
with onto:
    sync_reasoner_hermit(infer_property_values=True)

inconsistentes = list(default_world.inconsistent_classes())
if inconsistentes:
    print("ALERTA: Classes inconsistentes:", inconsistentes)
else:
    print("Ontologia 100% consistente!\n")

def iri(nome):
    ent = default_world.search_one(iri=f"*#{nome}") or default_world.search_one(iri=f"*/{nome}")
    if ent:
        return f"<{ent.iri}>"
    return None

def iri_opcional(nomes):
    for n in nomes:
        res = iri(n)
        if res:
            return res
    return None

prefixos = """
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
"""

consultas_orsd = [
    (
        "CQ1 - Quais são os sintomas primários do TDM segundo o DSM-5?",
        prefixos + f"""
        SELECT DISTINCT ?sintomaPrimario ?descricao
        WHERE {{
          ?sintomaPrimario rdfs:subClassOf {iri("SintomaPrimrio")} .
          FILTER (?sintomaPrimario != {iri("SintomaDiagnosticoObrigatorio")})
          OPTIONAL {{ ?sintomaPrimario rdfs:comment ?descricao . }}
        }}
        """
    ),
    (
        "CQ2 - Quais são os sintomas secundários do TDM?",
        prefixos + f"""
        SELECT DISTINCT ?sintomaSecundario ?descricao
        WHERE {{
          ?sintomaSecundario rdfs:subClassOf {iri("SintomaSecundrio")} .
          OPTIONAL {{ ?sintomaSecundario rdfs:comment ?descricao . }}
        }}
        """
    ),
    (
        "CQ7 - Episódios que satisfazem o critério mínimo de cardinalidade (>= 5 sintomas) do DSM-5",
        prefixos + f"""
        SELECT ?paciente ?episodio (COUNT(DISTINCT ?sintoma) AS ?qtdSintomas)
        WHERE {{
          ?paciente {iri("participatedIn")} ?episodio .
          ?episodio rdf:type/rdfs:subClassOf* {iri("EpisdioDepressivoMaior")} .
          ?sintoma {iri("manifestedIn")} ?episodio .
          ?sintoma rdf:type/rdfs:subClassOf* {iri("Sintoma")} .
        }}
        GROUP BY ?paciente ?episodio
        HAVING (COUNT(DISTINCT ?sintoma) >= 5)
        ORDER BY DESC(?qtdSintomas)
        """
    ),
    (
        "CQ9 & CQ12 - Níveis de gravidade de um episódio depressivo (incluindo Não Especificado)",
        prefixos + f"""
        SELECT DISTINCT ?nivelGravidade ?episodio
        WHERE {{
          ?nivelGravidade rdf:type {iri("Gravidade")} .
          OPTIONAL {{ ?episodio {iri("Gravidade_1")} ?nivelGravidade . }}
        }}
        """
    ),
    (
        "CQ13 - Outros especificadores previstos pelo DSM-5 para o episódio depressivo",
        prefixos + f"""
        SELECT DISTINCT ?especificador ?episodio
        WHERE {{
          ?especificador rdf:type {iri("Especificador")} .
          OPTIONAL {{ ?episodio {iri("Especificador_1")} ?especificador . }}
        }}
        """
    ),
    (
        "CQ14, CQ15 & CQ16 - Fatores de risco ambientais e eventos adversos/estressantes",
        prefixos + f"""
        SELECT DISTINCT ?fator ?instancia ?paciente
        WHERE {{
          ?fator rdfs:subClassOf* {iri("ExperinciaAdversaNaInfncia")} .
          OPTIONAL {{
            ?instancia rdf:type ?fator .
            OPTIONAL {{ ?paciente {iri("participatedIn")} ?instancia . }}
          }}
        }}
        """
    ),
    (
        "CQ19 - Mapeamento de sintomas e suas descrições/expressões textuais associadas",
        prefixos + f"""
        SELECT DISTINCT ?sintoma ?categoria ?textoOuRotulo
        WHERE {{
          VALUES ?categoria {{ {iri("SintomaPrimrio")} {iri("SintomaSecundrio")} }}
          ?sintoma rdfs:subClassOf ?categoria .
          FILTER (?sintoma != {iri("SintomaDiagnosticoObrigatorio")})
          {{ ?sintoma rdfs:label ?textoOuRotulo . }}
          UNION
          {{ ?sintoma rdfs:comment ?textoOuRotulo . }}
        }}
        ORDER BY ?categoria ?sintoma
        """
    )
]

def formatar_valor(val):
    if hasattr(val, "name"):
        return val.name.replace("_", " ")
    s = str(val)
    if "#" in s:
        s = s.split("#")[-1]
    return s.replace("_", " ")

for titulo, query in consultas_orsd:
    print("=" * 95)
    print(titulo)
    print("-" * 95)
    resultados = list(default_world.sparql(query))
    if not resultados:
        print("Nenhum resultado encontrado.")
    else:
        for linha in resultados:
            valores_formatados = [formatar_valor(item) for item in linha]
            print(" | ".join(valores_formatados))
    print()