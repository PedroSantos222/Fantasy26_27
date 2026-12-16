from itertools import groupby
from math import ceil


class Player:
   def __init__(self, name, l=None, multas= None):
        self.name = name
        self.last_place_streak = 0
        if l is None:
            l =[]
        self.l = l
        if multas is None:
            multas = []
        self.multas = multas
    
   def GWpoints(self, a):
       self.l.append(a)
    
   def TotalPoints(self):
        i =0
        for x in self.l:
            i+=x
        return i 

   def totalMultas(self):
       return sum(self.multas)

   def MultasGameWeeks(self, n1, n2):
       return sum(self.multas[n1-1:n2])


pedro = Player("Pedro")
rui = Player("Rui")
nuno = Player("Nuno")
costa = Player("Costa")
tiago = Player("Tiago")
dias = Player("Dias")
sampaio = Player("Sampaio")
miguel = Player("Miguel")
maia = Player("Maia")
jamil = Player("Jamil")
peres = Player("Peres")
jota = Player("Jota")


Player_list = []
Player_list.append(pedro)
Player_list.append(rui)
Player_list.append(nuno)
Player_list.append(costa)
Player_list.append(tiago)
Player_list.append(dias)
Player_list.append(sampaio)
Player_list.append(miguel)
Player_list.append(maia)
Player_list.append(jamil)
Player_list.append(peres)
Player_list.append(jota)



def classificationGameWeek(n):
  points = {player: player.l[n-1] for player in Player_list}
  ranking = sorted(points.items(), key = lambda x: x[1], reverse= True)
 
  position = 1

 
  for score,group in groupby(ranking, key= lambda x: x[1]):
     group = list(group)
     number = len(group)

     fine = ceil(sum(max(0,p-6) for p in range(position, position+number))/number)

     is_last = position + number -1 == len(Player_list)
       
     for player,points in group:
         if is_last:
             player.last_place_streak +=1
             player_fine = fine + player.last_place_streak -1 
         else:
             player.last_place_streak = 0
             player_fine = fine
         print(f" {position}: {player.name}: {points}, Fine : {player_fine}")
         player.multas.append(player_fine)
     position += number

def currentClassication():
    points = {player: player.TotalPoints() for player in Player_list}
    ranking = dict(sorted(points.items(), key = lambda x: x[1], reverse = True))
    for position, (player, points) in enumerate(ranking.items(), start=1):
        print(f"{position} : {player.name} : {points}")

def currentTotalFines():
    points = {player: player.totalMultas() for player in Player_list}
    ranking = dict(sorted(points.items(), key = lambda x: x[1], reverse = True))
    for position, (player, multas) in enumerate(ranking.items(), start=1):
        print(f"{position} : {player.name} : {multas}")

def FinesGameweeks(n1,n2):
    points = {player: player.MultasGameWeeks(n1,n2) for player in Player_list}
    ranking = dict(sorted(points.items(), key = lambda x: x[1], reverse = True))
    for position, (player, multas) in enumerate(ranking.items(), start=1):
        print(f"{position} : {player.name} : {multas}")

def AllTotalMultas():
    return sum([player.totalMultas() for player in Player_list])

#Gameweek1
print("GAMEWEEK 1")

pedro.GWpoints(58)
costa.GWpoints(61)
rui.GWpoints(58)
peres.GWpoints(43)
nuno.GWpoints(62)
maia.GWpoints(66)
sampaio.GWpoints(52)
jamil.GWpoints(58)
dias.GWpoints(47)
jota.GWpoints(53)
tiago.GWpoints(58)
miguel.GWpoints(58)

classificationGameWeek(1)


#Gameweek2
print("GAMEWEEK 2")


pedro.GWpoints(83-4)
costa.GWpoints(63)
rui.GWpoints(77)
peres.GWpoints(89)
nuno.GWpoints(58)
maia.GWpoints(71)
sampaio.GWpoints(86)
jamil.GWpoints(93)
dias.GWpoints(52)
jota.GWpoints(60)
tiago.GWpoints(59)
miguel.GWpoints(45-4)

classificationGameWeek(2)


#Gameweek3
print("GAMEWEEK 3")


pedro.GWpoints(43)
costa.GWpoints(50)
rui.GWpoints(44)
peres.GWpoints(35)
nuno.GWpoints(50)
maia.GWpoints(42)
sampaio.GWpoints(44)
jamil.GWpoints(38)
dias.GWpoints(53)
jota.GWpoints(55)
tiago.GWpoints(51)
miguel.GWpoints(68)

classificationGameWeek(3)

FinesGameweeks(1,3)

#Gameweek4
print("GAMEWEEK 4")


pedro.GWpoints(58)
costa.GWpoints(66)
rui.GWpoints(64)
peres.GWpoints(54)
nuno.GWpoints(59)
maia.GWpoints(74)
sampaio.GWpoints(62)
jamil.GWpoints(57)
dias.GWpoints(63)
jota.GWpoints(68)
tiago.GWpoints(60)
miguel.GWpoints(56-4)

classificationGameWeek(4)


#Gameweek5
print("GAMEWEEK 5")


pedro.GWpoints(133)
costa.GWpoints(140)
rui.GWpoints(133)
peres.GWpoints(133)
nuno.GWpoints(124)
maia.GWpoints(120-4)
sampaio.GWpoints(103)
jamil.GWpoints(117)
dias.GWpoints(133)
jota.GWpoints(119)
tiago.GWpoints(56)
miguel.GWpoints(91-4)

classificationGameWeek(5)

#Gameweek6
print("GAMEWEEK 6")


pedro.GWpoints(81)
costa.GWpoints(72)
rui.GWpoints(69)
peres.GWpoints(71)
nuno.GWpoints(74)
maia.GWpoints(68)
sampaio.GWpoints(80)
jamil.GWpoints(69)
dias.GWpoints(63-8)
jota.GWpoints(64)
tiago.GWpoints(81)
miguel.GWpoints(65-4)

classificationGameWeek(6)


#Gameweek7
print("GAMEWEEK 7")


pedro.GWpoints(35)
costa.GWpoints(63)
rui.GWpoints(50)
peres.GWpoints(54)
nuno.GWpoints(44)
maia.GWpoints(41)
sampaio.GWpoints(48)
jamil.GWpoints(42)
dias.GWpoints(55)
jota.GWpoints(39-4)
tiago.GWpoints(36)
miguel.GWpoints(26)

classificationGameWeek(7)


#Gameweek8
print("GAMEWEEK 8")

pedro.GWpoints(62-4)
costa.GWpoints(52)
rui.GWpoints(69)
peres.GWpoints(66)
nuno.GWpoints(57)
maia.GWpoints(75)
sampaio.GWpoints(56)
jamil.GWpoints(63)
dias.GWpoints(58)
jota.GWpoints(57-4)
tiago.GWpoints(46)
miguel.GWpoints(53)

classificationGameWeek(8)

#Gameweek9
print("GAMEWEEK 9")

pedro.GWpoints(56)
costa.GWpoints(64)
rui.GWpoints(58)
peres.GWpoints(44)
nuno.GWpoints(56)
maia.GWpoints(42)
sampaio.GWpoints(53)
jamil.GWpoints(59)
dias.GWpoints(42)
jota.GWpoints(51)
tiago.GWpoints(59)
miguel.GWpoints(45)

classificationGameWeek(9)


#Gameweek10
print("GAMEWEEK 10")

pedro.GWpoints(66)
costa.GWpoints(92-4)
rui.GWpoints(66)
peres.GWpoints(74)
nuno.GWpoints(85)
maia.GWpoints(99)
sampaio.GWpoints(86-4)
jamil.GWpoints(75)
dias.GWpoints(67)
jota.GWpoints(75)
tiago.GWpoints(72)
miguel.GWpoints(69)

classificationGameWeek(10)

FinesGameweeks(4,10)


#Gameweek11
print("GAMEWEEK 11")


pedro.GWpoints(51)
costa.GWpoints(61)
rui.GWpoints(77)
peres.GWpoints(71)
nuno.GWpoints(53)
maia.GWpoints(46)
sampaio.GWpoints(57)
jamil.GWpoints(54-4)
dias.GWpoints(70-4)
jota.GWpoints(48)
tiago.GWpoints(63)
miguel.GWpoints(66)

classificationGameWeek(11)


#Gameweek12
print("GAMEWEEK 12")


pedro.GWpoints(76)
costa.GWpoints(79)
rui.GWpoints(72)
peres.GWpoints(76)
nuno.GWpoints(82)
maia.GWpoints(62)
sampaio.GWpoints(79)
jamil.GWpoints(72)
dias.GWpoints(68)
jota.GWpoints(51-4)
tiago.GWpoints(73)
miguel.GWpoints(80-4)

classificationGameWeek(12)

print("Current Classification")

pedro.GWpoints(69)
costa.GWpoints(45)
rui.GWpoints(56)
maia.GWpoints(81)
jamil.GWpoints(89)
nuno.GWpoints(55)
sampaio.GWpoints(54)
peres.GWpoints(48)
dias.GWpoints(90)
jota.GWpoints(50)
tiago.GWpoints(46)
miguel.GWpoints(50)

classificationGameWeek(13)

print("Multas Gameweeks 11-13")
FinesGameweeks(11,13)


currentClassication()

print("TotalMultas")
currentTotalFines()

print("Total Acumulado")
print(AllTotalMultas())

