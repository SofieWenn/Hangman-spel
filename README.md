# Hangman med Poängsystem och Levels

## Beskrivning

Detta är en avancerad version av det klassiska spelet Hangman, utvecklat i Python med grafiken hanterad av Pygame.

Spelet utmanar spelaren att gissa ett dolt ord, bokstav för bokstav. För varje felgissning byggs hängställningen upp, och gissar man fel för många gånger avslutas spelet.

Spelet har ett unikt progression- och belöningssystem:

    Poängsystem: Spelaren får poäng för varje korrekt gissad bokstav.

    Stjärnsystem: Hela ord belönas med stjärnor.

    Levelsystem: Spelaren avancerar i nivåer efter att ha klarat ord.

## Tekniker som använts

    Språk: Python

    Grafik/Spel-loop: Pygame

    Logik: Hantering av ordlistor, poängberäkning, nivåprogression.

## Krav

För att köra spelet behöver du ha Python och Pygame installerat:

    Python (Version [3.12])

    Pygame
    pip install pygame

## Hur man kör spelet

1. Klona repot:
git clone [https://github.com/SofieWenn/Hangman-spel]

2. Kör huvudfilen:
Starta spelet genom att exekvera huvudskriptet (oftast main.py eller liknande):

python main.py

## Hur man spelar
Använd tangentbordet för att gissa bokstäver. Tryck på enter när du har valt en bokstav. Om du gissar rätt dyker bokstaven upp på linjen/linjerna ovanför och du får poäng, men om du gissar fel byggs en del av häng-ställningen upp. När du har gissat hela ordet får du en ny level och några stjärnor. Om du gissar fel för många gånger byggs ställningen upp helt och gubben blir hängd.