import random
from random import Random
from typing import Dict
deck=[]
Suits = ["clubs","diamonds","hearts","spades"]
Cards = ["2","3","4","5","6","7","8","9","10","Jack","Queen","King","Ace"]
Points= [2,3,4,5,6,7,8,9,10,10,10,10,11]
CardsPoints = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9, '10': 10,'Jack': 10, 'Queen': 10, 'King': 10, 'Ace': 11}
for suit in Suits:
    for card in CardsPoints:
            Dict={'suit':suit,'card':card, 'points':CardsPoints[card]}
            deck.append(Dict)
player1=[]
sumpl1=0
player2=[]
sumpl2=0
a=deck[random.randrange(0,51)]
deck.remove(a)
player1.append(a)
a=deck[random.randrange(0,50)]
player2.append(a)
deck.remove(a)
a=deck[random.randrange(0,49)]
player1.append(a)
deck.remove(a)
a=deck[random.randrange(0,48)]
player2.append(a)
deck.remove(a)
sumpl1=player1[0]['points']+player1[1]['points']
sumpl2=player2[0]['points']+player2[1]['points']
print('Точките на дилъра са :', sumpl1)
print('Твоите точки са :', sumpl2)
if(sumpl2==21):
    print('Blackjack, you win')
    quit()
want = input('Do you want to continue? (yes/no)')
if want != 'yes' and want != 'no':
    quit()
counter=47
pt=2
if want == 'yes':
    while want=='yes':
        a=deck[random.randrange(0,counter)]
        counter-=1
        player2.append(a)
        deck.remove(a)
        sumpl2+=player2[pt]['points']
        pt+=1
        print('Точките на дилъра са :', sumpl1)
        print('Твоите точки са :', sumpl2)
        if(sumpl2>21):
            print('You lose')
            quit()
        elif (sumpl2 == 21):
            print('Blackjack, you win')
            quit()
        want = input('Do you want to continue? (yes/no)')
        if want != 'yes' or want != 'no':
            quit
want='no'
pt=2
while want=='no':
    if(sumpl1>sumpl2):
        print('You lose')
        quit()
    a=deck[random.randrange(0,counter)]
    counter-=1
    player1.append(a)
    deck.remove(a)
    sumpl1+=player1[pt]['points']
    pt+=1
    print('Точките на дилъра са :', sumpl1)
    print('Твоите точки са :', sumpl2)
    if(sumpl1>21):
        print('You win')
        quit()
    elif(sumpl1>sumpl2):
        print('You lose')
        quit()

