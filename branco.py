turma = {
    "Ana": {"idade": 17, "notas": [8, 9, 7]},
    "Pedro": {"idade": 18, "notas": [6, 7, 8]},
    "Mariana": {"idade": 17, "notas": [9, 10, 8]}
}
turma["Enrico"] = {"idade": 18,"notas":[9,9,10]}
medias = []
for k,v in turma.items():
    m = sum(v["notas"])/len(v["notas"])
    print(f"{k} teve a média: {m}")




