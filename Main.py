#Dicionario que guarda as informações de inicialização
dialogo1 = {
    "pt": {
        "hello": "Boas vindas ao apolipse!"
    },
    "en": {
        "hello": "Welcome to the apocalipse!"
    }
}
#pede o input e verifica se está dentro do dicionario
lang = input("Idioma (pt ou en): ").lower().strip()
while True:
    if lang not in dialogo1:  
        print('Idioma não suportado')
        lang = input("Idioma (pt ou en): ").lower().strip()
    else:
        break

    
print(dialogo1[lang]["hello"])