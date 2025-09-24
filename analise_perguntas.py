import pandas as pd
import os
import matplotlib.pyplot as plt

# Lista das 15 perguntas do quiz
perguntas = [
    {"pergunta": "O que significa a palavra biodiversidade?",
     "alternativas": ["Diversidade de roupas", "Diversidade de seres vivos (plantas, animais e microrganismos)",
                      "Quantidade de lixo", "Tipos de casas"],
     "resposta": "Diversidade de seres vivos (plantas, animais e microrganismos)",
     "imagem_resposta": "biodiversidade.png"},
    {"pergunta": "Qual desses animais pode ser encontrado na região rural de Minas Gerais?",
     "alternativas": ["Onça-parda", "Pinguim", "Urso polar", "Camelo"],
     "resposta": "Onça-parda",
     "imagem_resposta": "onça_parda.png"},
    {"pergunta": "As árvores da região, como os ipês, produzem qual gás essencial para nossa respiração?",
     "alternativas": ["Oxigênio", "Gás carbônico", "Metano", "Nitrogênio"],
     "resposta": "Oxigênio",
     "imagem_resposta": "ipe.png"},
    {"pergunta": "Qual desses resíduos deve ser colocado no lixo reciclável?",
     "alternativas": ["Restos de comida", "Plásticos limpos", "Guardanapos sujos", "Cascas de frutas"],
     "resposta": "Plásticos limpos",
     "imagem_resposta": "reciclagem.png"},
    {"pergunta": "O que é mais sustentável para beber água?",
     "alternativas": ["Usar copo ou garrafinha reutilizável", "Comprar garrafinhas plásticas todo dia",
                      "Beber direto da mangueira", "Encher sacolas plásticas de água"],
     "resposta": "Usar copo ou garrafinha reutilizável",
     "imagem_resposta": "garrafa.png"},
    {"pergunta": "Qual fonte de energia é considerada renovável?",
     "alternativas": ["Carvão mineral", "Energia solar", "Petróleo", "Gás natural"],
     "resposta": "Energia solar",
     "imagem_resposta": "energia_solar.png"},
    {"pergunta": "Qual prática ajuda a economizar água em casa?",
     "alternativas": ["Deixar a torneira aberta ao escovar os dentes", "Tomar banhos longos",
                      "Usar mangueira para varrer calçada", "Reaproveitar a água da chuva"],
     "resposta": "Reaproveitar a água da chuva",
     "imagem_resposta": "agua_chuva.png"},
    {"pergunta": "Qual animal é símbolo do cerrado brasileiro?",
     "alternativas": ["Lobo-guará", "Urso panda", "Canguru", "Girafa"],
     "resposta": "Lobo-guará",
     "imagem_resposta": "lobo_guara.png"},
    {"pergunta": "Qual a importância das abelhas para o meio ambiente?",
     "alternativas": ["Produzem mel apenas", "Polinizam plantas e ajudam na produção de alimentos",
                      "São perigosas", "Não têm importância"],
     "resposta": "Polinizam plantas e ajudam na produção de alimentos",
     "imagem_resposta": "abelhas.png"},
    {"pergunta": "O que é reciclagem?",
     "alternativas": ["Reutilizar lixo sem tratamento", "Transformar materiais usados em novos produtos",
                      "Queimar resíduos", "Jogar lixo em outro lugar"],
     "resposta": "Transformar materiais usados em novos produtos",
     "imagem_resposta": "reciclagem2.png"},
    {"pergunta": "Qual desses animais está ameaçado de extinção no Brasil?",
     "alternativas": ["Tatu-bola", "Gato doméstico", "Galinha", "Sabiá"],
     "resposta": "Tatu-bola",
     "imagem_resposta": "tatu_bola.png"},
    {"pergunta": "Qual atitude ajuda a reduzir o lixo produzido?",
     "alternativas": ["Comprar mais embalagens descartáveis", "Reciclar e reutilizar materiais",
                      "Usar copos plásticos sempre", "Trocar brinquedos por novos"],
     "resposta": "Reciclar e reutilizar materiais",
     "imagem_resposta": "reutilizar.png"},
    {"pergunta": "O que acontece quando desmatamos florestas?",
     "alternativas": ["Aumenta a biodiversidade", "Animais e plantas perdem seu habitat",
                      "Melhora o ar", "Cresce mais água"],
     "resposta": "Animais e plantas perdem seu habitat",
     "imagem_resposta": "desmatamento.png"},
    {"pergunta": "Qual gás está relacionado ao aquecimento global?",
     "alternativas": ["Gás oxigênio", "Gás carbônico (CO2)", "Gás hélio", "Gás argônio"],
     "resposta": "Gás carbônico (CO2)",
     "imagem_resposta": "aquecimento.png"},
    {"pergunta": "Qual dessas atitudes protege os rios e lagos?",
     "alternativas": ["Jogar lixo na rua", "Descartar óleo de cozinha no ralo",
                      "Usar produtos de limpeza em excesso", "Não jogar lixo nem óleo no esgoto"],
     "resposta": "Não jogar lixo nem óleo no esgoto",
     "imagem_resposta": "rios.png"}
]

# Criar DataFrame
df = pd.DataFrame(perguntas)

# 📌 1. Número total de perguntas
print(f"\n🔢 Total de perguntas: {len(df)}")

# 📌 2. Conferir imagens
pasta_imagens = "imagem/"
df["imagem_existe"] = df["imagem_resposta"].apply(
    lambda x: os.path.exists(os.path.join(pasta_imagens, x))
)

print("\n📷 Conferência de imagens:")
print(df[["pergunta", "imagem_resposta", "imagem_existe"]])

# 📌 3. Quantidade de alternativas por pergunta
df["num_alternativas"] = df["alternativas"].apply(len)
print("\n📌 Número de alternativas por pergunta:")
print(df["num_alternativas"].value_counts())

# 📌 4. Respostas corretas únicas (para ver variedade)
print("\n📌 Respostas únicas:")
print(df["resposta"].value_counts())

# --- Visualizações ---
# Quantidade de alternativas
df["num_alternativas"].value_counts().plot(kind="bar", title="Distribuição por nº de alternativas")
plt.show()

# Conferência de imagens
df["imagem_existe"].value_counts().plot(kind="bar", title="Imagens encontradas vs faltantes")
plt.show()