def planet(id):
    planets = {1 :"mercury" ,2 :"venus",3 :'earth',4 :'jupiter',5 :'mars',6 : 'saturn',7 : 'uranus',8 : 'nepturns',9 : 'pluto'}
    if id > 9 or id < 1 :
      return 'invalid key'
    else:
      return planets[id]

id = int(input('enter planet id'))
p = planet(id)
print('planet name is:',p)
