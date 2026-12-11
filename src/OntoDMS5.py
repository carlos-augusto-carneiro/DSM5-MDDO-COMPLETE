import os
from owlready2 import *

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PREDEFINED_ONTOLOGIES["http://purl.org/nemo/gufo#"] = os.path.join(BASE_DIR, "owl/gufo.owl")

arquivo_ontologia = os.path.join(BASE_DIR, "owl/DMS5_povoada.owl")
onto = get_ontology(arquivo_ontologia).load()

ns = onto.EpisdioDepressivoMaior.namespace
gufo_ns = onto.get_namespace("http://purl.org/nemo/gufo#")

individuos_preservar = {
    "Leve", "Moderado", "Grave", "NoEspecificado",
    "CaractersticasAtpicas", "CaractersticasMelanclicas",
    "CaractersticasMistas", "Catatonia", "IncioNoPeriparto",
    "PadroSazonal", "SofrimentoAnsioso"
}
for ind in list(onto.individuals()):
    if ind.name not in individuos_preservar:
        destroy_entity(ind)

with onto:
    class participatesIn(ObjectProperty): namespace = gufo_ns
    class participatedIn(ObjectProperty): namespace = gufo_ns
    class mediates(ObjectProperty): namespace = gufo_ns
    class inheresIn(ObjectProperty): namespace = gufo_ns
    class manifestedIn(ObjectProperty): namespace = gufo_ns

    dra_camila = ns.Adulto("Dra_Camila_Nogueira")
    dra_camila.label = [locstr("Dra. Camila Nogueira", lang="pt")]

    dr_rafael = ns.Adulto("Dr_Rafael_Vasconcelos")
    dr_rafael.label = [locstr("Dr. Rafael Vasconcelos", lang="pt")]

    mariana = ns.Adulto("Mariana_Almeida")
    mariana.label = [locstr("Mariana Almeida", lang="pt")]

    helena = ns.Adulto("Helena_Almeida")
    helena.label = [locstr("Helena Almeida", lang="pt")]

    acomp_mariana = ns.AcompanhamentoClnico("Acompanhamento_Mariana")
    acomp_mariana.mediates = [dra_camila, mariana]

    vinculo_mariana_helena = ns.VnculoFamiliar("Vinculo_Mariana_Helena")
    vinculo_mariana_helena.mediates = [mariana, helena]

    tdm_mariana = ns.TranstornoDepressivoMaiorEmEpisdio("TDM_Mariana")
    tdm_mariana.is_a.append(ns.TranstornoDepressivoMaiorRecorrente)
    tdm_mariana.inheresIn = [mariana]

    tdm_helena = ns.TranstornoDepressivoMaior("TDM_Helena")
    tdm_helena.inheresIn = [helena]

    cardio_mariana = ns.DoenaCardiovascular("Hipertensao_Mariana")
    cardio_mariana.inheresIn = [mariana]

    cooc_mariana = ns.CoocorrnciaClnica("Coocorrencia_Mariana")
    cooc_mariana.mediates = [tdm_mariana, cardio_mariana]

    ep_mariana = ns.EpisdioDepressivoMaior("Episodio_Mariana_2026")
    ep_mariana.Gravidade_1 = [ns.Grave]
    ep_mariana.Especificador_1 = [ns.CaractersticasMelanclicas]
    ep_mariana.Psicotico = [True]
    ep_mariana.dataInicio = ["2026-07-10"]
    ep_mariana.dataFim = ["2026-09-20"]

    tdm_mariana.manifestedIn = [ep_mariana]

    trauma_mariana = ns.ExperinciaAdversaNaInfncia("Trauma_Infantil_Mariana")
    mariana.participatedIn = [ep_mariana, trauma_mariana]

    sintomas_mariana = [
        ns.HumorDeprimido("Sintoma_Mariana_01_Humor"),
        ns.PerdaDeInteresseOuPrazer("Sintoma_Mariana_02_Anedonia"),
        ns.IdeaoSuicida("Sintoma_Mariana_03_Ideacao"),
        ns.PerturbaoDoSono("Sintoma_Mariana_04_Sono"),
        ns.InutilidadeOuCulpaExcessiva("Sintoma_Mariana_05_Culpa"),
        ns.AgitaoOuRetardoPsicomotor("Sintoma_Mariana_06_Psicomotor"),
    ]
    for s in sintomas_mariana:
        s.inheresIn = [mariana]
        s.manifestedIn = [ep_mariana]

    lucas = ns.Adulto("Lucas_Ferreira")
    lucas.label = [locstr("Lucas Ferreira", lang="pt")]

    acomp_lucas = ns.AcompanhamentoClnico("Acompanhamento_Lucas")
    acomp_lucas.mediates = [dr_rafael, lucas]

    tdm_lucas = ns.TranstornoDepressivoMaiorEmEpisdio("TDM_Lucas")
    tdm_lucas.is_a.append(ns.TranstornoDepressivoMaiorDeEpisdionico)
    tdm_lucas.inheresIn = [lucas]

    diabetes_lucas = ns.Diabetes("Diabetes_Lucas")
    diabetes_lucas.inheresIn = [lucas]

    cooc_lucas = ns.CoocorrnciaClnica("Coocorrencia_Lucas")
    cooc_lucas.mediates = [tdm_lucas, diabetes_lucas]

    ep_lucas = ns.EpisdioDepressivoMaior("Episodio_Lucas_2026")
    ep_lucas.Gravidade_1 = [ns.Moderado]
    ep_lucas.Especificador_1 = [ns.SofrimentoAnsioso]
    ep_lucas.Psicotico = [False]
    ep_lucas.dataInicio = ["2026-08-05"]
    ep_lucas.dataFim = ["2026-10-01"]

    tdm_lucas.manifestedIn = [ep_lucas]
    lucas.participatedIn = [ep_lucas]

    sintomas_lucas = [
        ns.HumorDeprimido("Sintoma_Lucas_01_Humor"),
        ns.AlteraoDePesoOuApetite("Sintoma_Lucas_02_Apetite"),
        ns.PerturbaoDoSono("Sintoma_Lucas_03_Sono"),
        ns.FadigaOuPerdaDeEnergia("Sintoma_Lucas_04_Fadiga"),
        ns.DificuldadeDeConcentrao("Sintoma_Lucas_05_Concentracao"),
    ]
    for s in sintomas_lucas:
        s.inheresIn = [lucas]
        s.manifestedIn = [ep_lucas]

    sofia = ns.CrianaEAdolescente("Sofia_Mendes")
    sofia.label = [locstr("Sofia Mendes", lang="pt")]

    acomp_sofia = ns.AcompanhamentoClnico("Acompanhamento_Sofia")
    acomp_sofia.mediates = [dra_camila, sofia]

    tdm_sofia = ns.TranstornoDepressivoMaiorEmRemissoCompleta("TDM_Sofia")
    tdm_sofia.is_a.append(ns.TranstornoDepressivoMaiorDeEpisdionico)
    tdm_sofia.inheresIn = [sofia]

    AllDifferent([dra_camila, dr_rafael, mariana, helena, lucas, sofia])
    AllDifferent(sintomas_mariana + sintomas_lucas)

onto.save(file=arquivo_ontologia, format="rdfxml")
print("Salvo com sucesso! IRI de participatedIn:", participatedIn.iri)