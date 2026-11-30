print("ciaooo")


meme_dict = {
            "CRINGE": "Qualcosa di eccezionalmente strano o imbarazzante",
            "LOL": "Una risposta comune a qualcosa di divertente",
            "DAMN" : "Un' esclamazione americana oramai mondiale, abbreviazione di dannazione!",
            "GNG" : "Si pronuncia 'gheng' e si usa per dire qualcosa e basta."
            }

parola = input("Scrivi una parola che non capisci (usa solo lettere maiuscole!): ")

if parola in meme_dict.keys():
    print(meme_dict[parola])
else:
    print("Ci dispiace, la parole non si trova nel NEWERS-DICTIONARY.")
