import streamlit as st
import time  # Para delays em efeitos

# CSS personalizado para melhor layout
st.markdown("""
<style>
    .stApp {
        background-image: url("images/nature-background.jpg");
        background-size: cover;
        background-position: center;
        color: #008000;
        padding: 20px;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 15px;
        padding: 15px 30px;
        font-size: 18px;
        font-weight: bold;
        transition: background-color 0.3s, transform 0.2s;
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    .stButton>button:hover {
        background-color: #008000;
        transform: scale(1.05);
    }
    .stRadio > label {
        font-size: 18px;
        padding: 15px;
        background-color: #FFA500;
        border-radius: 10px;
        margin-bottom: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        transition: background-color 0.3s;
    }
    .stRadio > label:hover {
        background-color: #b2ebf2;
    }
    .stProgress > div > div {
        background-color: #FFA500;
        border-radius: 10px;
    }
    h1, h2, h3 {
        color: #2e7d32;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.1);
    }
    .pergunta {
        color: #1b5e20;
        font-weight: bold;
        font-size: 24px;
    }
    @keyframes bounce {
        0%, 20%, 50%, 80%, 100% {transform: translateY(0);}
        40% {transform: translateY(-15px);}
        60% {transform: translateY(-7px);}
    }
    .bounce {
        animation: bounce 2s infinite;
    }
    .next-question {
        text-align: center;
        font-size: 16px;
        color: #2e7d32;
        margin-top: 10px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Lista de perguntas
perguntas = [
    {"pergunta": "O que significa a palavra biodiversidade?",
     "alternativas": ["Diversidade de roupas", "Diversidade de seres vivos (plantas, animais e microrganismos)",
                      "Quantidade de lixo", "Tipos de casas"],
     "resposta": "Diversidade de seres vivos (plantas, animais e microrganismos)",
     "imagem_resposta": "biodiversidade.png"},
    {"pergunta": "Qual desses animais pode ser encontrado na região rural de Minas Gerais?",
     "alternativas": ["Onça-parda", "Pinguim", "Urso polar", "Camelo"], "resposta": "Onça-parda",
     "imagem_resposta": "onça_parda.png"},
    {"pergunta": "As árvores da região, como os ipês, produzem qual gás essencial para nossa respiração?",
     "alternativas": ["Oxigênio", "Gás carbônico", "Metano", "Nitrogênio"], "resposta": "Oxigênio",
     "imagem_resposta": "ipe.png"},
    {"pergunta": "O que devemos fazer com uma garrafa plástica depois de usá-la para proteger rios como o Rio das Mortes?",
     "alternativas": ["Jogar no rio", "Jogar no lixo comum", "Reciclar", "Queimar"], "resposta": "Reciclar",
     "imagem_resposta": "reciclagem 3.png"},
    {"pergunta": "Qual desses é um exemplo de energia limpa que poderia ser usada nas comunidades do Campo das Vertentes?",
     "alternativas": ["Carvão mineral", "Energia solar", "Petróleo", "Gás natural"], "resposta": "Energia solar",
     "imagem_resposta": "energia_solar.png"},
    {"pergunta": "Qual inseto é fundamental para a polinização das flores do pequi e do ipê?",
     "alternativas": ["Mosquito", "Abelha", "Barata", "Cupim"], "resposta": "Abelha", "imagem_resposta": "abelha.png"},
    {"pergunta": "Como podemos economizar água e proteger nascentes da região?",
     "alternativas": ["Tomando banhos mais curtos", "Deixando torneiras abertas", "Lavando calçadas com mangueira",
                      "Jogando lixo em rios"], "resposta": "Tomando banhos mais curtos", "imagem_resposta": "agua.png"},
    {"pergunta": "Qual desses animais da fauna local é um mamífero?",
     "alternativas": ["Sapo-cururu", "Tartaruga", "Morcego", "Jacaré"], "resposta": "Morcego",
     "imagem_resposta": "morcego.png"},
    {"pergunta": "A coleta seletiva nas escolas de Nazareno serve para:",
     "alternativas": ["Jogar tudo no mesmo lixo", "Separar materiais recicláveis", "Guardar comida",
                      "Produzir energia elétrica diretamente"], "resposta": "Separar materiais recicláveis",
     "imagem_resposta": "coleta_seletiva.png"},
    {"pergunta": "Qual desses frutos é típico do Cerrado presente no Campo das Vertentes e importante para aves e animais?",
     "alternativas": ["Pequi", "Maçã verde", "Kiwi", "Pera"], "resposta": "Pequi", "imagem_resposta": "pequi.png"},
    {"pergunta": "Qual bioma é predominante na região do Campo das Vertentes, em transição com a Mata Atlântica?",
     "alternativas": ["Caatinga", "Cerrado", "Pampa", "Pantanal"], "resposta": "Cerrado",
     "imagem_resposta": "cerrado.png"},
    {"pergunta": "O que acontece quando queimadas ocorrem em excesso nos campos e matas da região?",
     "alternativas": ["Solo mais fértil para sempre", "Animais como o lobo-guará perdem habitat",
                      "Aumenta oxigênio no ar", "Clima fica mais fresco"],
     "resposta": "Animais como o lobo-guará perdem habitat", "imagem_resposta": "lobo.png"},
    {"pergunta": "O que é um animal em extinção na região?",
     "alternativas": ["Vive muito tempo", "Tem cor rara", "Corre risco de desaparecer, como o tamanduá-bandeira",
                      "Vive apenas em zoológicos"], "resposta": "Corre risco de desaparecer, como o tamanduá-bandeira",
     "imagem_resposta": "tamandua.png"},
    {"pergunta": "O desmatamento em áreas da Mata Atlântica no Campo das Vertentes causa principalmente:",
     "alternativas": ["Mais chuva", "Perda de biodiversidade local", "Mais oxigênio", "Crescimento de rios"],
     "resposta": "Perda de biodiversidade local", "imagem_resposta": "desmatamento2.png"},
    {"pergunta": "O que é reciclagem?",
     "alternativas": ["Transformar lixo em novos produtos", "Guardar lixo por muito tempo", "Jogar lixo em aterros",
                      "Queimar lixo"], "resposta": "Transformar lixo em novos produtos",
     "imagem_resposta": "reciclagem.png"}
]

# Inicializa session_state
if "tela_atual" not in st.session_state:
    st.session_state.tela_atual = "capa"
if "indice" not in st.session_state:
    st.session_state.indice = 0
if "pontos" not in st.session_state:
    st.session_state.pontos = 0
if "vidas" not in st.session_state:
    st.session_state.vidas = 3
if "pergunta_respondida" not in st.session_state:
    st.session_state.pergunta_respondida = False
if "resposta_correta" not in st.session_state:
    st.session_state.resposta_correta = None
if "nivel" not in st.session_state:
    st.session_state.nivel = 1

# Página 1: Capa
if st.session_state.tela_atual == "capa":
    st.image("imagem/capa_quiz.png", caption="Bem-vindo ao Guardiões da Natureza Digital!", width='stretch')
    if st.button("Vamos lá, Guardião! 🚀"):
        st.session_state.tela_atual = "pergunta"
        st.rerun()

# Página 2: Perguntas
elif st.session_state.tela_atual == "pergunta":
    st.write("Renderizando tela de pergunta")  # Depuração
    if st.session_state.indice >= len(perguntas) or st.session_state.vidas <= 0:
        st.session_state.tela_atual = "capa"
        st.session_state.indice = 0
        st.session_state.pontos = 0
        st.session_state.vidas = 5
        st.session_state.pergunta_respondida = False
        st.session_state.resposta_correta = None
        st.session_state.nivel = 1
        st.rerun()

    q = perguntas[st.session_state.indice]
    st.progress((st.session_state.indice + 1) / len(perguntas))
    st.write(f"📍 Pergunta {st.session_state.indice + 1} de {len(perguntas)} - Nível {st.session_state.nivel}")
    st.markdown("🦉 **Mascote Coruja:** Vamos lá, pequeno guardião! Pense bem! 🌿")
    st.markdown(f'<h2 class="pergunta">{q["pergunta"]}</h2>', unsafe_allow_html=True)
    resposta = st.radio("Escolha uma opção:", q["alternativas"], index=None)

    if not st.session_state.pergunta_respondida:
        if st.button("Enviar Resposta 🚀"):
            if resposta is None:
                st.warning("Selecione uma opção primeiro! 😊")
            else:
                st.session_state.pergunta_respondida = True
                st.session_state.resposta_correta = (resposta == q["resposta"])
                if st.session_state.resposta_correta:
                    st.session_state.pontos += 1
                else:
                    st.session_state.vidas -= 1
                st.session_state.tela_atual = "feedback"
                st.rerun()

# Página 3: Feedback
elif st.session_state.tela_atual == "feedback":
    q = perguntas[st.session_state.indice]
    if st.session_state.resposta_correta:
        st.success("✅ Acertou! Você é um super guardião! 🌟")
    else:
        st.error(f"❌ Errou! A resposta certa é: {q['resposta']}. Não desanime, vamos aprender! 📚")

    try:
        st.image(f"imagem/{q['imagem_resposta']}", caption="Olha só que legal!", use_container_width=True)
    except Exception as e:
        st.write(f"Erro ao carregar imagem de resposta: {e}")  # Depuração

    # Sobe de nível a cada 5 perguntas
    if (st.session_state.indice + 1) % 5 == 0 and st.session_state.indice + 1 < len(perguntas):
        st.session_state.nivel += 1
        st.success("🎊 Você subiu de nível! Continue assim!")
        time.sleep(2)

    # Exibir pontuação e vidas
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Pontos 🌟", st.session_state.pontos)
    with col2:
        st.metric("Vidas ❤️", st.session_state.vidas)
    st.info(f"Nível {st.session_state.nivel}: Guardião Iniciante" if st.session_state.nivel == 1 else f"Nível {st.session_state.nivel}: Guardião Avançado")

    # Se acabou ou perdeu todas as vidas → ir para tela final
    if st.session_state.indice + 1 >= len(perguntas) or st.session_state.vidas <= 0:
        time.sleep(2)  # pausa rápida para mostrar o feedback
        st.session_state.tela_atual = "final"
        st.rerun()
    else:
        # Só mostra botão se ainda há próximas perguntas
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("Próxima Pergunta ➡️"):
                st.session_state.indice += 1
                st.session_state.pergunta_respondida = False
                st.session_state.resposta_correta = None
                st.session_state.tela_atual = "pergunta"
                st.rerun()

        st.markdown('<p class="next-question">Clique para a próxima aventura!</p>', unsafe_allow_html=True)


# Página 4: Final (Pódio e Estatísticas)
elif st.session_state.tela_atual == "final":
    st.header("🏆 Fim da Jornada, Guardião! 🌿")

    total_perguntas = len(perguntas)
    acertos = st.session_state.pontos
    erros = total_perguntas - acertos

    # Pódio lúdico
    if acertos >= 12:
        st.subheader("🥇 Você é um **Guardião Mestre da Natureza!** 🌟")
        st.image("imagem/podio_ouro.png", caption="Medalha de Ouro", use_container_width=True)
    elif acertos >= 8:
        st.subheader("🥈 Muito bem! Você é um **Guardião Aventureiro!** 🚀")
        st.image("imagem/podio_prata.png", caption="Medalha de Prata", use_container_width=True)
    else:
        st.subheader("🥉 Continue treinando, pequeno **Guardião Júnior!** 💚")
        st.image("imagem/podio_bronze.png", caption="Medalha de Bronze", use_container_width=True)

    # Estatísticas
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Perguntas Totais", total_perguntas)
    with col2:
        st.metric("Acertos ✅", acertos)
    with col3:
        st.metric("Erros ❌", erros)

    st.success(f"Pontuação final: {st.session_state.pontos} pontos")
    st.info(f"Nível alcançado: {st.session_state.nivel}")

    st.balloons()

    if st.button("🔄 Jogar Novamente"):
        st.session_state.tela_atual = "capa"
        st.session_state.indice = 0
        st.session_state.pontos = 0
        st.session_state.vidas = 3
        st.session_state.pergunta_respondida = False
        st.session_state.resposta_correta = None
        st.session_state.nivel = 1
        st.rerun()
