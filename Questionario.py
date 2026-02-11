# Questionário sobre baleias 

perguntas = [
    {
        "pergunta": "Qual é a maior espécie de baleia?",
        "opcoes": ["A) Baleia-jubarte", "B) Baleia-azul", "C) Baleia-cinzenta", "D) Baleia-beluga"],
        "resposta": "B"
    },
    {
        "pergunta": "As baleias pertencem a qual grupo de animais?",
        "opcoes": ["A) Peixes", "B) Répteis", "C) Mamíferos", "D) Anfíbios"],
        "resposta": "C"
    },
    {
        "pergunta": "Qual baleia é conhecida por seus saltos impressionantes?",
        "opcoes": ["A) Baleia-jubarte", "B) Baleia-azul", "C) Baleia-franca", "D) Baleia-anã"],
        "resposta": "A"
    },
    {
        "pergunta": "As baleias respiram por:",
        "opcoes": ["A) Brânquias", "B) Pele", "C) Pulmões", "D) Cauda"],
        "resposta": "C"
    },
    {
        "pergunta": "Qual dessas baleias vive principalmente no Ártico?",
        "opcoes": ["A) Baleia-azul", "B) Baleia-beluga", "C) Baleia-jubarte", "D) Baleia-cinzenta"],
        "resposta": "B"
    },
    {
        "pergunta": "O que as baleias usam para se comunicar?",
        "opcoes": ["A) Luzes", "B) Ondas elétricas", "C) Sons", "D) Cheiros"],
        "resposta": "C"
    },
    {
        "pergunta": "Qual destas baleias possui barbatanas muito longas?",
        "opcoes": ["A) Baleia-franca", "B) Baleia-jubarte", "C) Baleia-azul", "D) Baleia-beluga"],
        "resposta": "B"
    },
    {
        "pergunta": "As baleias são encontradas em:",
        "opcoes": ["A) Apenas rios", "B) Apenas lagos", "C) Oceanos", "D) Desertos"],
        "resposta": "C"
    },
    {
        "pergunta": "Qual baleia é famosa por seu canto complexo?",
        "opcoes": ["A) Baleia-beluga", "B) Baleia-jubarte", "C) Baleia-azul", "D) Baleia-franca"],
        "resposta": "B"
    },
    {
        "pergunta": "As baleias se alimentam principalmente de:",
        "opcoes": ["A) Plantas", "B) Pedras", "C) Plâncton e peixes", "D) Corais"],
        "resposta": "C"
    }
]

pontuacao = 0
erros = []

print("🐋 Questionário sobre Baleias 🐋\n")

for i, q in enumerate(perguntas):
    print(f"Pergunta {i + 1}: {q['pergunta']}")
    for opcao in q["opcoes"]:
        print(opcao)

    resposta_usuario = input("Sua resposta (A, B, C ou D): ").upper()
    print()

    if resposta_usuario == q["resposta"]:
        pontuacao += 1
    else:
        erros.append((i + 1, q["resposta"]))

print("Resultado Final")
print(f"Você acertou {pontuacao} de {len(perguntas)} perguntas.\n")

if erros:
    print("❌ Questões que você errou:")
    for numero, resposta_correta in erros:
        print(f"- Pergunta {numero}: resposta correta era {resposta_correta}")
else:
    print("🎉 Parabéns! Você acertou todas!")
