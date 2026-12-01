# nu sk det finns ett master mind spel. där det ska finnas 2 olika lägen ett svårtare, lätt
# det svåra ska kunna ha ex 6691 
# det lätta ska inte kunn ha samm av 2 siftror ex: ej (6691) utan 6712 ( har inte 2 av samma)







KÖR = True
while KÖR:
    
    print(" hej hej och vällkommen till master mijnd. spelets regelr är följande: \n   Du har 12 drag på dig att gissa en 4 sifrig kombentaion. ändast siffror mällan 1-6 får skivas ")
    
    
# här finns alla standard grejor.   
    import random 
    Ut_lst = [" "," "," "," "," "," "," "," "," "," "," "," "]
    x = 0
    giss_list = [" "," "," "," "," "," "," "," "," "," "," "," "]
    #✔️✅✔☐ ❌
    i=0
    kvar = 11
# funktionen som väljer svårighets grad. 1(enkel) eller 2(svår) 
    def inmat_LeS(txt):
          while True:
                   try:
                        x = int(input(txt))
                        if x > 2:
                            print("ogiltigt välj 1 eller 2")
                            continue
                        elif x == 1:
                              return 1
                        elif x == 2:
                              return 2
                   except ValueError:
                       print("ogiltigt ändast 1 eller 2 tack. ")
    '''
    Denna funktion står för säker inmatning av val för svårihetsgrad
    '''
    def inmat(txt):
        while True:
            x = input(txt)
            if  len(x) != 4 or not x.isdigit() or not all(1 <= int(siffra) <= 6 for siffra in x):
                print("endast SIFFROR mellan 1 - 6 !")
                continue
            else:
                return x
    '''
    denn funtion är säker inmatning för gissningar ^^^^^^^. 
    '''
    def num_svår(): 
        lst_ut = []
        for i in range(0,4):
            lst_ut.append(random.randint(1,6))
        return lst_ut
    '''
    denna funktion slumpar fram talen till den svåra listan
    '''
    def num_enkel(): # leornado gjorde funktioenn :D   yay 
          #alt ska köras 4 gånger. 
        möjliga_tal = [1,2,3,4,5,6]
        fack_tal = []
        for i in range(0,4):
            # jag har nu plockat ut ett tal från listan 
            fack_tal.append(möjliga_tal.pop(random.randint(0,(len(möjliga_tal)-1))))
          #jag behöver ja poulationen av listan 
        return fack_tal
    '''
    denna funktion slumpar fram talen till den enkla listan
    '''

# UI building. 
# kontrol   # ska kolla gissnignen)
# nu har vi fått fram ett rätt svar och ska gämför den med rätt lista från svår relle lätt 
# huvud program yay :D 
 # Ö ska det check markesen
# haha ska bli till feedbacken 
    if inmat_LeS("välj lätt(1) eller svårt(2)---> ") == 1:
            slump_tal = num_enkel()
    else:
            slump_tal = num_svår()

    while True:
        feed_back = ""
        gissning = inmat("gissa en 4 siffrig kombenation tack--> ")   # voictor byggde feed_back ´en så det gick ju bra. 
        gissning = [int(siffra) for siffra in gissning]
        if gissning  == enumerate(slump_tal): 
                    feed_back += {4*"✅"} 
                    print("a")
                    break
        for index, tal in enumerate(slump_tal):
            if gissning[index] == tal: # rätt 
                feed_back += "✅"
                #print("b")
            elif slump_tal.__contains__(gissning[index]): # bara finns med 
                feed_back += "✔"
                #print("c")
        Ut_lst[x] =  gissning and feed_back # här ska en kolla sak in
        giss_list[x] = gissning
    
    
    
    
        print (slump_tal)
        x+=1
        if  "✅✅✅✅" in feed_back :
            print ( "grattis du har vunnigt, du ska vara mycket stolt över dig själv")
            break
        elif kvar == 0:
            print (f" tyvärr så har du slut på drag :( talet var  {slump_tal}   ")
            break
        print(f"drag# {"Drag":>9}  {"Feedback":>18}\n {"-"*35} ")
        
          
        
        
        kvar = kvar -1 
        for i in range (12,0,-1):
    # men bara på plats 1 vill jag skriva.
                print (f"{i:>3}#,  {giss_list[i-1]}     {Ut_lst[i-1]}     \n")
   

    while True: 
        Å = input("vill du köra igen ja(j) eller nej(n) ?").lower()
        if Å == "j" :          
            print ("vi kör ingen lycka till") 
            break
        elif Å == "n":
                    print ("då kör vi inte igen hej då tills vidare")
                    print (" programet har här och med avslutats")
                    KÖR = False 
                    break
        elif  Å  != "j" or "n": 
               print ("skriv j eller n för jag och nej !!")
  


