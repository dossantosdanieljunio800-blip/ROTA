print("================================")
print("       SISTEMA ROTA")
print("   INTELIGÊNCIA LOGÍSTICA")
print("================================")

print("Sistema iniciado!")

print("CADASTRO DE DESTINOS")

destinos = []
destinos_com_coordenadas = []
# o .strip() remove os espaços digitados no nome, então se digitar apenas espaço, dá erro (false)
while len(destinos) < 3:
    nome_destino = input('digite seu destino: ').strip()
    if nome_destino == "": # se não digitar nada, o destino será inválido
        print("destino inválido!")
    else:
        destinos.append(nome_destino)
print('destinos cadastrados: ', destinos) #apenas destinos escritos serão cadastrados

cidade = input('digite sua cidade: ')

try: 
    latitude = float(input('digite a latitude: '))
    longitude = float(input('digite a longitude: '))
except ValueError:
    print("Sua latitue e longitude está inválida, digite números decimais!")
print('cidade: ', cidade)
print('latitude: ', latitude)
print('longitude: ', longitude)
if latitude <= 90 and longitude <= 180 and latitude >= -90 and longitude >= -180:
    destino = { # destino = {} é um dicionário
        'cidade': cidade,
        'latitude': latitude,
        'longitude': longitude
    } # uma string tem que se colocar o nome entre aspas, numeros não precisam de aspas.
    destinos_com_coordenadas.append(destino) #o destino foi adicionado à lista, por isso tem o 'append'.
    print("destino cadastrado com sucesso!")
else:
    print("coordenadas inválidas!")
for registro in destinos_com_coordenadas: # percorre todos os elementos da lista destinos_com_coor...
    print("===============================")
    print("Cidade: ", registro['cidade']) # busca o valor da cidade do dicionário destino
    print("Latitude: ", registro['latitude']) # busca o valor da latitude do dicionário destino
    print("Longitude: ", registro['longitude']) # busca o valor da longitude do dicionário destino
    # quando se tem um dicionário, é possível acessar os valores através das chaves dentro do parenteses.