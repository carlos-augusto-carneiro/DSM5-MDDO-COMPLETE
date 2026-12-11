# DMS5-MDDO

---

## Configuração do Ambiente

Para rodar as consultas e scripts do projeto, recomenda-se a criação de um ambiente virtual (`venv`).

### 1. Criar o ambiente virtual

**Windows:**
```
python -m venv venv
```
**Linux/MacOs**
```
python3 -m venv venv
```

### 2. Ativar o ambiente virtual

**Windows**
```
venv\Scripts\activate
```
**Linux/MacOs**
```
source venv/bin/activate
```

### 3. Instalar as dependências
O arquivo requirements.txt contém as bibliotecas necessárias para executar as consultas na ontologia:
```
pip install -r requirements.txt
```

## Visão geral da Ontologia
DMS5-MDDO é uma ontologia de domínio (fundamentada em OntoUML) sobre o Transtorno Depressivo Maior (TDM), construída a partir dos critérios diagnósticos do DSM-5.

Ela está organizada em quatro visões complementares:
- Pessoa (VisãoPessoas): Fases de vida, papéis clínicos/familiares, traço de neuroticismo e eventos clínicos.

- Sintomas (VisãoSintomas): Os nove critérios sintomatológicos do DSM-5, divididos entre primários e secundários.

- Condição de Saúde e Comorbidade (CondiçãoDeSaúde): Transtornos mentais e condições clínicas associadas ao TDM.

- Eventos e Diagnóstico (EventVision): Eventos clínicos, episódios depressivos maiores, curso, status clínico, gravidade e especificadores.

## Visões do Modelo

### 1. Pessoa
**Pessoa** (`«kind»`) é o elemento central do modelo, possuindo duas formas principais de especialização e variação:
* **Fases de vida (`fase_da_vida` - disjunta e completa):** Dividida em **Criança e Adolescente** (`«phase»`) e **Adulto** (`«phase»`), além da fase contextual **Pessoa em Luto** (`«phase»`).
* **Papéis clínicos e sociais (`PapelClinico`):** Inclui **Paciente** (`«role»`), **Profissional de saúde** (`«role»`), **Parente** (`«role»`) e **Indivíduo com Histórico Depressivo** (`«historicalRole»`).
* **Relatores sociais e clínicos:** Os papéis são mediados pelos relatores **Acompanhamento Clínico** (gerando a relação material `Acompanha` entre *Profissional de saúde* e *Paciente*) e **Vínculo Familiar** (gerando a relação material `éParenteDe` entre *Parente* e *Paciente*).
* **Predisposição:** A pessoa é caracterizada pelo traço intrínseco de **Neuroticismo** (`«mode»`), que o DSM-5 associa à predisposição ao transtorno.

### 2. Sintomas
**Sintoma** (`«mode»`) é um modo intrínseco que existe apenas como característica de uma **Pessoa**. Está dividido pelo conjunto de generalização `CategoriaDiagnostica` (disjunto e completo) em dois ramos:
* **Sintoma Primário (`«subkind»`):** Composto pelos dois sintomas cardeais obrigatórios (`TipoDeSintomaPrimário`):
  1. **Humor deprimido** (`«subkind»`)
  2. **Perda de interesse ou prazer** (`«subkind»`)
* **Sintoma Secundário (`«subkind»`):** Composto pelos outros sete critérios do DSM-5 (`TipoDeSintomaSecundario`):
  3. **Alteração de peso ou apetite** (`«subkind»`)
  4. **Perturbação do sono** (`«subkind»`)
  5. **Agitação ou retardo psicomotor** (`«subkind»`)
  6. **Fadiga ou perda de energia** (`«subkind»`)
  7. **Dificuldade de concentração** (`«subkind»`)
  8. **Ideação suicida** (`«subkind»`)
  9. **Inutilidade ou culpa excessiva** (`«subkind»`)

Essa estrutura permite verificar computacionalmente a regra diagnóstica dos cinco sintomas (exigindo de 1 a 2 sintoma(s) primário(s) e de 0 a 7 secundário(s), totalizando no mínimo 5 sintomas).

### 3. Condição de Saúde e Comorbidade
**Condição de saúde** (`«mode»`) caracteriza a **Pessoa** e se divide em dois grandes subtipos (`Condições`):
* **Transtorno mental (`«subkind»`):** Subdividido em **Transtorno de ansiedade**, **Transtorno por uso de substâncias**, **Transtorno da personalidade borderline** e o próprio **Transtorno depressivo maior (TDM)** (`«subkind»`).
* **Condição clínica (`«subkind»`):** Subdividida em **Diabetes** (`«subkind»`) e **Doença cardiovascular** (`«subkind»`).

Uma condição de saúde só é classificada como **Comorbidade** (`«role»`) quando ocorre simultaneamente ao TDM em um mesmo indivíduo. Essa relação é mediada pelo relator **Coocorrência clínica** (`«relator»`), que estabelece a relação material derivada `coocorreCom` entre o *Transtorno depressivo maior* e a *Comorbidade*.

### 4. Eventos e Diagnóstico
Esta visão modela a dimensão temporal e diagnóstica através da superclasse abstrata **EventoClinico** (`«event»`), que possui os atributos `dataInicio` (`1`) e `dataFim` (`0..1`):
* **Fatores de Risco:**
  * **Experiência adversa na infância** (`«event»`): Conta com a participação obrigatória de *Criança e Adolescente* (`1..*`). Ela `predispoeA` um *Evento estressante de vida* e `aumentaRiscoPara` um *Episódio depressivo maior*.
  * **Evento estressante de vida** (`«event»`): Relaciona-se via `podeDesencadear` com o *Episódio depressivo maior*.
* **Episódio depressivo maior (`«event»`):** Evento no qual participa o *Indivíduo com Histórico Depressivo* (`1` para `1..*`), manifestando o **Transtorno depressivo maior** (`1`) e os sintomas clínicos (**Sintoma Primário** `[1..2]` e **Sintoma Secundário** `[0..7]`). Possui os seguintes atributos:
  * `Psicotico` (`boolean`)
  * `Gravidade` (`«enumeration»`): *Leve*, *Moderado*, *Grave* ou *Não especificado*.
  * `Especificador` (`«enumeration»`): *Sofrimento ansioso*, *Características mistas*, *Características melancólicas*, *Características atípicas*, *Catatonia*, *Início no periparto* ou *Padrão sazonal*.
* **Fases do TDM:** O **Transtorno depressivo maior** varia em dois eixos disjuntos e completos:
  * **Curso (`CursoDoTDM`):** *Transtorno depressivo maior de episódio único* (`«phase»`) ou *Transtorno depressivo maior recorrente* (`«phase»`).
  * **Status Clínico (`StatusClinicoDoTDM`):** *Transtorno depressivo maior em episódio* (`«phase»`), *Transtorno depressivo maior em remissão parcial* (`«phase»`) ou *Transtorno depressivo maior em remissão completa* (`«phase»`).

---

## Síntese Arquitetural

**Pessoa** é o fio condutor de toda a ontologia. Um indivíduo carrega traços de predisposição, sintomas e condições de saúde (`«mode»`), além de participar de eventos de risco e episódios clínicos (`«event»`). O **Episódio depressivo maior** reúne a manifestação temporal dos sintomas cardeais e secundários e atualiza o diagnóstico do **Transtorno depressivo maior**. Dessa forma, o modelo permite inferir semanticamente se um quadro clínico atinge os critérios do DSM-5, qual é o seu estadiamento (curso, gravidade e remissão) e quais comorbidades e fatores ambientais acompanham o paciente.
