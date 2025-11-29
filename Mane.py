meme_dict = {
    "CRINGE": "Algo excepcionalmente raro o embarazoso",
    "LOL": "Una respuesta común a algo gracioso",
    "GG": "Good Game",
    "CREEPY": "Aterrador, siniestro",
    "GRAX": "Decir gracias"
}

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict.keys():
    print("Significado:", meme_dict[word])
else:
    print("Esa palabra no está en mi diccionario :(")
