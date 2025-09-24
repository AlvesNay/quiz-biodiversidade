import streamlit as st
import time

# Lista de perguntas completa (15 perguntas)
perguntas = [
    {"pergunta": "O que significa a palavra biodiversidade?",
     "alternativas": ["Diversidade de roupas", "Diversidade de seres vivos (plantas, animais e microrganismos)",
                      "Quantidade de lixo", "Tipos de casas"],
     "resposta": "Diversidade de seres vivos (plantas, animais e microrganismos)"},
    {"pergunta": "Qual desses animais pode ser encontrado na região rural de Minas Gerais?",
     "alternativas": ["Onça-parda", "Pinguim", "Urso polar", "Camelo"],
     "resposta": "Onça-parda"},
    {"pergunta": "As árvores da região, como os ipês, produzem qual gás essencial para nossa respiração?",
     "alternativas": ["Oxigênio", "Gás carbônico", "Metano", "Nitrogênio"],
     "resposta": "Oxigênio"},
    {
        "pergunta": "O que devemos fazer com uma garrafa plástica depois de usá-la para proteger rios como o Rio das Mortes?",
        "alternativas": ["Jogar no rio", "Jogar no lixo comum", "Reciclar", "Queimar"],
        "resposta": "Reciclar"},
    {
        "pergunta": "Qual desses é um exemplo de energia limpa que poderia ser usada nas comunidades do Campo das Vertentes?",
        "alternativas": ["Carvão mineral", "Energia solar", "Petróleo", "Gás natural"],
        "resposta": "Energia solar"},
    {"pergunta": "Qual inseto é fundamental para a polinização das flores do pequi e do ipê?",
     "alternativas": ["Mosquito", "Abelha", "Barata", "Cupim"],
     "resposta": "Abelha"},
    {"pergunta": "Como podemos economizar água e proteger nascentes da região?",
     "alternativas": ["Tomando banhos mais curtos", "Deixando torneiras abertas", "Lavando calçadas com mangueira",
                      "Jogando lixo em rios"],
     "resposta": "Tomando banhos mais curtos"},
    {"pergunta": "Qual desses animais da fauna local é um mamífero?",
     "alternativas": ["Sapo-cururu", "Tartaruga", "Morcego", "Jacaré"],
     "resposta": "Morcego"},
    {"pergunta": "A coleta seletiva nas escolas de Nazareno serve para:",
     "alternativas": ["Jogar tudo no mesmo lixo", "Separar materiais recicláveis", "Guardar comida",
                      "Produzir energia elétrica diretamente"],
     "resposta": "Separar materiais recicláveis"},
    {
        "pergunta": "Qual desses frutos é típico do Cerrado presente no Campo das Vertentes e importante para aves e animais?",
        "alternativas": ["Pequi", "Maçã verde", "Kiwi", "Pera"],
        "resposta": "Pequi"},
    {"pergunta": "Qual bioma é predominante na região do Campo das Vertentes, em transição com a Mata Atlântica?",
     "alternativas": ["Caatinga", "Cerrado", "Pampa", "Pantanal"],
     "resposta": "Cerrado"},
    {"pergunta": "O que acontece quando queimadas ocorrem em excesso nos campos e matas da região?",
     "alternativas": ["Solo mais fértil para sempre", "Animais como o lobo-guará perdem habitat",
                      "Aumenta oxigênio no ar", "Clima fica mais fresco"],
     "resposta": "Animais como o lobo-guará perdem habitat"},
    {"pergunta": "O que é um animal em extinção na região?",
     "alternativas": ["Vive muito tempo", "Tem cor rara", "Corre risco de desaparecer, como o tamanduá-bandeira",
                      "Vive apenas em zoológicos"],
     "resposta": "Corre risco de desaparecer, como o tamanduá-bandeira"},
    {"pergunta": "O desmatamento em áreas da Mata Atlântica no Campo das Vertentes causa principalmente:",
     "alternativas": ["Mais chuva", "Perda de biodiversidade local", "Mais oxigênio", "Crescimento de rios"],
     "resposta": "Perda de biodiversidade local"},
    {"pergunta": "O que é reciclagem?",
     "alternativas": ["Transformar lixo em novos produtos", "Guardar lixo por muito tempo", "Jogar lixo em aterros",
                      "Queimar lixo"],
     "resposta": "Transformar lixo em novos produtos"}
]

# Inicializa session_state
if "indice" not in st.session_state:
    st.session_state.indice = 0
if "pontos" not in st.session_state:
    st.session_state.pontos = 0
if "pergunta_respondida" not in st.session_state:
    st.session_state.pergunta_respondida = False

# Título apenas uma vez
st.title("🛡️ Guardiões da Natureza Digital: Quiz da Biodiversidade")

indice = st.session_state.indice

# Fim do quiz
if indice >= len(perguntas):
    st.success(f"🎉 Fim do jogo! Você fez {st.session_state.pontos} pontos de {len(perguntas)}.")
    if st.button("Jogar novamente"):
        st.session_state.indice = 0
        st.session_state.pontos = 0
        st.session_state.pergunta_respondida = False
        st.rerun()
    st.stop()

# Pergunta atual
q = perguntas[indice]
st.subheader(f"Pergunta {indice + 1}: {q['pergunta']}")
resposta = st.radio("Escolha uma opção:", q["alternativas"], index=0, key=f"radio_{indice}")

# Botão Enviar Resposta
if not st.session_state.pergunta_respondida:
    if st.button("Enviar Resposta"):
        if resposta == q["resposta"]:
            st.success("✅ Acertou!")
            st.session_state.pontos += 1
        else:
            st.error(f"❌ Errou! A resposta certa é: {q['resposta']}")

        # Pausa para o usuário ver o feedback e depois avança automaticamente
        time.sleep(2)
        st.session_state.indice += 1
        st.session_state.pergunta_respondida = False
        st.rerun()

import streamlit as st

# Lista de perguntas completa (15 perguntas)
perguntas = [
    {"pergunta": "O que significa a palavra biodiversidade?",
     "alternativas": ["Diversidade de roupas", "Diversidade de seres vivos (plantas, animais e microrganismos)",
                      "Quantidade de lixo", "Tipos de casas"],
     "resposta": "Diversidade de seres vivos (plantas, animais e microrganismos)"},
    {"pergunta": "Qual desses animais pode ser encontrado na região rural de Minas Gerais?",
     "alternativas": ["Onça-parda", "Pinguim", "Urso polar", "Camelo"],
     "resposta": "Onça-parda"},
    {"pergunta": "As árvores da região, como os ipês, produzem qual gás essencial para nossa respiração?",
     "alternativas": ["Oxigênio", "Gás carbônico", "Metano", "Nitrogênio"],
     "resposta": "Oxigênio"},
    {
        "pergunta": "O que devemos fazer com uma garrafa plástica depois de usá-la para proteger rios como o Rio das Mortes?",
        "alternativas": ["Jogar no rio", "Jogar no lixo comum", "Reciclar", "Queimar"],
        "resposta": "Reciclar"},
    {
        "pergunta": "Qual desses é um exemplo de energia limpa que poderia ser usada nas comunidades do Campo das Vertentes?",
        "alternativas": ["Carvão mineral", "Energia solar", "Petróleo", "Gás natural"],
        "resposta": "Energia solar"},
    {"pergunta": "Qual inseto é fundamental para a polinização das flores do pequi e do ipê?",
     "alternativas": ["Mosquito", "Abelha", "Barata", "Cupim"],
     "resposta": "Abelha"},
    {"pergunta": "Como podemos economizar água e proteger nascentes da região?",
     "alternativas": ["Tomando banhos mais curtos", "Deixando torneiras abertas", "Lavando calçadas com mangueira",
                      "Jogando lixo em rios"],
     "resposta": "Tomando banhos mais curtos"},
    {"pergunta": "Qual desses animais da fauna local é um mamífero?",
     "alternativas": ["Sapo-cururu", "Tartaruga", "Morcego", "Jacaré"],
     "resposta": "Morcego"},
    {"pergunta": "A coleta seletiva nas escolas de Nazareno serve para:",
     "alternativas": ["Jogar tudo no mesmo lixo", "Separar materiais recicláveis", "Guardar comida",
                      "Produzir energia elétrica diretamente"],
     "resposta": "Separar materiais recicláveis"},
    {
        "pergunta": "Qual desses frutos é típico do Cerrado presente no Campo das Vertentes e importante para aves e animais?",
        "alternativas": ["Pequi", "Maçã verde", "Kiwi", "Pera"],
        "resposta": "Pequi"},
    {"pergunta": "Qual bioma é predominante na região do Campo das Vertentes, em transição com a Mata Atlântica?",
     "alternativas": ["Caatinga", "Cerrado", "Pampa", "Pantanal"],
     "resposta": "Cerrado"},
    {"pergunta": "O que acontece quando queimadas ocorrem em excesso nos campos e matas da região?",
     "alternativas": ["Solo mais fértil para sempre", "Animais como o lobo-guará perdem habitat",
                      "Aumenta oxigênio no ar", "Clima fica mais fresco"],
     "resposta": "Animais como o lobo-guará perdem habitat"},
    {"pergunta": "O que é um animal em extinção na região?",
     "alternativas": ["Vive muito tempo", "Tem cor rara", "Corre risco de desaparecer, como o tamanduá-bandeira",
                      "Vive apenas em zoológicos"],
     "resposta": "Corre risco de desaparecer, como o tamanduá-bandeira"},
    {"pergunta": "O desmatamento em áreas da Mata Atlântica no Campo das Vertentes causa principalmente:",
     "alternativas": ["Mais chuva", "Perda de biodiversidade local", "Mais oxigênio", "Crescimento de rios"],
     "resposta": "Perda de biodiversidade local"},
    {"pergunta": "O que é reciclagem?",
     "alternativas": ["Transformar lixo em novos produtos", "Guardar lixo por muito tempo", "Jogar lixo em aterros",
                      "Queimar lixo"],
     "resposta": "Transformar lixo em novos produtos"}
]

# Inicializa session_state
if "indice" not in st.session_state:
    st.session_state.indice = 0
if "pontos" not in st.session_state:
    st.session_state.pontos = 0
if "pergunta_respondida" not in st.session_state:
    st.session_state.pergunta_respondida = False

# Título apenas uma vez
st.title("🛡️ Guardiões da Natureza Digital: Quiz da Biodiversidade")

indice = st.session_state.indice

# Fim do quiz
if indice >= len(perguntas):
    st.success(f"🎉 Fim do jogo! Você fez {st.session_state.pontos} pontos de {len(perguntas)}.")
    if st.button("Jogar novamente"):
        st.session_state.indice = 0
        st.session_state.pontos = 0
        st.session_state.pergunta_respondida = False
        st.rerun()
    st.stop()

# Pergunta atual
q = perguntas[indice]
st.subheader(f"Pergunta {indice + 1}: {q['pergunta']}")
resposta = st.radio("Escolha uma opção:", q["alternativas"], index=0, key=f"radio_{indice}")

# Botão Enviar Resposta
if not st.session_state.pergunta_respondida:
    if st.button("Enviar Resposta"):
        if resposta == q["resposta"]:
            st.success("✅ Acertou!")
            st.session_state.pontos += 1
        else:
            st.error(f"❌ Errou! A resposta certa é: {q['resposta']}")
        st.session_state.pergunta_respondida = True

# Botão Próxima pergunta
if st.session_state.pergunta_respondida:
    if st.button("Próxima pergunta"):
        st.session_state.indice += 1
        st.session_state.pergunta_respondida = False
        st.rerun()
