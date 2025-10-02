# Importerar bibliotek
import pygame, sys
from pygame.locals import *
import sys
import random
import os

# Funktionsanrop, måste anropas efter import av pygame-modulen och innan någon annan Pygame-funktion anropas
pygame.init()

#FPS = 30    # Frames per second inställning
#fpsClock = pygame.time.Clock()

# Returnerar pygame.Surface-objektet för fönstret. (400, 300) anger fönstrets bredd och höjd i pixlar.
screen = pygame.display.set_mode((1000, 1000))

# Gör att texten 'Hangman' visas högst upp i fönstret
pygame.display.set_caption('Hangman')

# Sätter upp färgerna
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Skapar ett fontobjekt för att rita text på skärmen
font = pygame.font.SysFont("Garamond", 40)  # Ändrar storlek här om man vill ha större text eller annat typsnitt
font_two = pygame.font.SysFont("Goudy Stout", 40)

wordDictionary = ['Myra', 'babian', 'grävling', 'fladdermus', 'björn', 'bäver', 'kamel', 'dromedar', 'katt', 'mussla', 'kobra', 'gris', 'häst', 'puma', 'geting', 'humla', 'bi', 'broms', 'prärievarg', 'kråka', 'rådjur', 'hund', 'skalbagge', 'åsna', 'anka', 'örn', 'snok', 'räv', 'groda', 'get', 'gås', 'hök', 'insekt', 'känguru', 'koalabjörn', 'lejon', 'ödla', 'lama', 'mullvard', 'apa', 'älg', 'mus', 'mulåsna', 'vattenödla', 'utter', 'uggla', 'panda', 'papegoja', 'duva', 'pyton', 'kanin', 'vädur', 'råtta', 'korp', 'ren', 'noshörning', 'lax', 'säl', 'haj', 'får', 'åsna', 'skunk', 'sengångare', 'orm', 'spindel', 'stork', 'svan', 'tiger', 'padda', 'forell', 'kalkon', 'sköldpadda', 'vessla', 'val', 'varg', 'pungdjur', 'zebra']

correct_guess = False

max_misses = 12
misses = 0
errors = 0
guesses = []
guess = ""
done = False
secret_word = "HANGMAN"
guessed_letters = []

# Spelarstatistik
player_coins = 0
player_stars = 0
player_level = 1

game_over = False
game_won = False

# För animationer
animated_stars = []
animated_coins = []

# Laddar bilderna från root
root = r"E:\Python\hangmanGame\img"
#bottom_image_path = os.path.join(root, 'botten.png')
standing_path = os.path.join(root, 'vertical_post.png')
plank_path = os.path.join(root, 'horizontal_beam.png')
leaning_post_path = os.path.join(root, 'snedplanka.png')
rope_path = os.path.join(root, 'repet.png')
snare_path = os.path.join(root, 'snare.png')

hangman_head_path = os.path.join(root, 'huvud.png')
hangman_body_path = os.path.join(root, 'body.png')
hangman_leftarm_path = os.path.join(root, 'arm_L.png')
hangman_rightarm_path = os.path.join(root, 'arm_R.png')
hangman_leftleg_path = os.path.join(root, 'leg_L.png')
hangman_rightleg_path = os.path.join(root, 'leg_R.png')


level_bar_path = os.path.join(root, 'level.png')
coin_bar_path = os.path.join(root, 'coinbar.png')
health_bar_path = os.path.join(root, 'healthbar.png')
star_bar_path = os.path.join(root, 'Starmenu.png')
heart_path = os.path.join(root, 'heart.png')
coin_path = os.path.join(root, 'Star-Game-Gold-Coin.png')
star_path = os.path.join(root, 'stjarna.png')
box_path = os.path.join(root, 'box.png')
lose_path = os.path.join(root, 'sorry.png')
win_path = os.path.join(root, 'grattis.png')
#background = pygame.image.load('E:/Python/HangmanGame/img/grass_background.jpg')

""" Load the images """
# Bars bilder
level_bar_image = pygame.image.load(level_bar_path)
level_bar_image = pygame.transform.scale(level_bar_image, (250, 100))   # Adjust the size
level_bar_image.set_colorkey((255, 255, 255))    # Makes white background (RGB 255, 255, 255) transparent

coin_bar_image = pygame.image.load(coin_bar_path)
coin_bar_image = pygame.transform.scale(coin_bar_image, (250, 100))   # Adjust the size
coin_bar_image.set_colorkey((255, 255, 255))    # Makes white background (RGB 255, 255, 255) transparent

health_bar_image = pygame.image.load(health_bar_path)
health_bar_image = pygame.transform.scale(health_bar_image, (250, 100))   # Adjust the size
health_bar_image.set_colorkey((255, 255, 255))    # Makes white background (RGB 255, 255, 255) transparent

star_bar_image = pygame.image.load(star_bar_path)
star_bar_image = pygame.transform.scale(star_bar_image, (250, 100))   # Adjust the size
star_bar_image.set_colorkey((255, 255, 255))    # Makes white background (RGB 255, 255, 255) transparent

heart_image = pygame.image.load(heart_path)
heart_image = pygame.transform.scale(heart_image, (50, 50)) # Adjust the size
heart_image.set_colorkey((255, 255, 255))    # Makes white background (RGB 255, 255, 255) transparent

coin_image = pygame.image.load(coin_path)
coin_image = pygame.transform.scale(coin_image, (50, 50))   # Adjust the size
coin_image.set_colorkey((255, 255, 255))    # Makes white background (RGB 255, 255, 255) transparent

star_image = pygame.image.load(star_path)
star_image = pygame.transform.scale(star_image, (50, 50))   # Adjust the size
star_image.set_colorkey((255, 255, 255))    # Makes white background (RGB 255, 255, 255) transparent

# Boxbild
box_image = pygame.image.load(box_path)
box_image = pygame.transform.scale(box_image, (100, 100)) # Adjust the size
box_image.set_colorkey((255, 255, 255)) # Makes white background (RGB 255, 255, 255) transparent

# Förlorarbild
lose_image = pygame.image.load(lose_path)
lose_image = pygame.transform.scale(lose_image, (300, 100))  # Adjust the size
lose_image.set_colorkey((255, 255, 255)) # Makes white background (RGB 255, 255, 255) transparent

# Vinstbild
win_image = pygame.image.load(win_path)
win_image = pygame.transform.scale(win_image, (300, 100))   # Adjust the size
win_image.set_colorkey((255, 255, 255)) # Makes white background (RGB 255, 255, 255) transparent

# Storlek på hangman
#man_x = 10
#man_y = 10

# Spelaren
player_pos = [400, 400]
player_input = ""

image_folder = os.path.join(os.path.dirname(__file__), "img")

# Hämtar den absoluta sökvägen till den här filens mapp
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Bygger sökvägen till img-mappen relativt till din kods plats
IMG_DIR = os.path.join(BASE_DIR, "img")

hangman_images = [] # Denna lista ska vara tom i början



# Lista med bilder i ordningen de ska visas vid ökande fel
HANGMAN_IMAGE_FILENAMES = [ 
    "botten.png",
    "vertical_post.png",
    "horizontal_beam.png",
    "snedplanka.png",
    "repet.png",
    "snare.png",
    "huvud.png",
    "body.png",
    "arm_L.png",
    "arm_R.png",
    "leg_L.png",
    "leg_R.png"
]

for img_name in HANGMAN_IMAGE_FILENAMES:    # Itererar genom filnamnen
    img_path = os.path.join(IMG_DIR, img_name)
    try:
        img = pygame.image.load(img_path)

        # Här skalas varje bild individuellt baserat på dess filnamn
        # Justerar (bredd, höjd) för hur stor varje individuell hangman-del ska vara
        if img_name == "botten.png":
            img = pygame.transform.scale(img, (300, 50))
        elif img_name == "vertical_post.png":
            img = pygame.transform.scale(img, (50, 300))
        elif img_name == "horizontal_beam.png":
            img = pygame.transform.scale(img, (300, 50))
        elif img_name == "snedplanka.png":
            img = pygame.transform.scale(img, (100, 100))
        elif img_name == "repet.png":
            img = pygame.transform.scale(img, (10, 100))
        elif img_name == "snare.png":
            img = pygame.transform.scale(img, (100, 100))
            img.set_colorkey((255, 255, 255))
        elif img_name == "huvud.png":
            img = pygame.transform.scale(img, (50, 50))
        elif img_name == "body.png":
            img = pygame.transform.scale(img, (50, 90))
        elif img_name == "arm_L.png":
            img = pygame.transform.scale(img, (50, 50))
        elif img_name == "arm_R.png":
            img = pygame.transform.scale(img, (50, 50))
        elif img_name == "leg_L.png":
            img = pygame.transform.scale(img, (30, 70))
        elif img_name == "leg_R.png":
            img = pygame.transform.scale(img, (30, 70))
        else: # För hangman.png och stickman.png om de är större "slutbilder"
            img = pygame.transform.scale(img, (150, 150))

        img.set_colorkey((255, 255, 255))   # Gör vit bakgrund transparent
        hangman_images.append(img)
    except pygame.error as e:
        print(f"Kunde inte ladda bild {img_path}: {e}")
        sys.exit()  # Exit ifall en kritisk bild inte kan laddas



""" for img_name in HANGMAN_IMAGE_FILENAMES:    # Iterate through filenames
    img_path = os.path.join(IMG_DIR, img_name)
    try:
        img = pygame.image.load(img_path)
        # Här är den enda platsen du skalar dessa bilder!
        # Justera (bredd, höjd) HÄR för hur stor varje individuell hangman-del ska vara
        #img = pygame.transform.scale(img, (300, 300))   # Scale to desired size
        #img.set_colorkey((255, 255, 255))   # Make white background transparent
        hangman_images.append(img)
    except pygame.error as e:
        print(f"Kunde inte ladda bild {img_path}: {e}")
        sys.exit()  # Exit if a critical image can't be loaded """

print("Welcome to hangman\n------------------------------------------")


''' Functions'''

# Funktion för att ladda bilderna
def draw_hangman_progress(errors):
    # Definiera en basposition för galgen/hängmannen
    # Alla relativa koordinater kommer att läggas till denna bas
    #print(f"draw_hangman_progress called with errors: {errors}")
    base_x = 250
    base_y = 100    # Börjar lite högre upp eftersom delarna kommer att "staplas"

    for i in range(errors + 1):
        if i < len(hangman_images):
            # Basen (botten.png) - Index 0
            if i == 0:
                # botten.png: placera basen längst ner på galgen
                screen.blit(hangman_images[i], (base_x + 120, base_y + 480))  # Exempel: 0 offset X, 150 offset Y

            # Den vertikala stolpen (vertical_post.png) - Index 1
            elif i == 1:
                # vertical_post.png: placera ovanpå basen, justera för att den ska se ut att stå rakt
                screen.blit(hangman_images[i], (base_x + 320, base_y + 180))   # Exempel: flytta 50 åt höger, 0 Y

            # Den horisontella plankan (horizontal_beam.png) - Index 2
            elif i == 2:
                # horizontal_beam.png: placera bakom vertical_post.png
                screen.blit(hangman_images[i], (base_x + 80, base_y + 170))

            # Den sneda stolpen (snedstolpe.png) - Index 2
            elif i == 3:
                # snedstolpe.png: placera så den stödjer den vertikala stolpen
                screen.blit(hangman_images[i], (base_x + 240, base_y + 200))

            # Repet (repet.png) - Index 3
            elif i == 4:
                # repet.png: häng ner från den horisontella delen
                screen.blit(hangman_images[i], (base_x + 130, base_y + 170))

            # Snaran (snare.png) - Index 4
            elif i == 5:
                # snare.png: under repet
                screen.blit(hangman_images[i], (base_x + 80, base_y + 250))

            # Huvudet (huvud.png) - Index 5
            elif i == 6:
                # huvud.png: häng från snaran
                screen.blit(hangman_images[i], (base_x + 120, base_y + 300))

            # Kroppen (body.png) - Index 6
            elif i == 7:
                # body.png: under huvudet
                screen.blit(hangman_images[i], (base_x + 120, base_y + 340))

            # arm_L.png - Index 7
            elif i == 8:
                # arm_L.png: bredvid kroppen (vänster sida)
                screen.blit(hangman_images[i], (base_x + 90, base_y + 340))

            # arm_R.png - Index 8
            elif i == 9:
                # arm_R.png: bredvid kroppen (höger sida)
                screen.blit(hangman_images[i], (base_x + 150, base_y + 340))

            # leg_L.png - Index 9
            elif i == 10:
                # leg_L.png: under kroppen (vänster sida)
                screen.blit(hangman_images[i], (base_x + 110, base_y + 410))

            # leg_R.png - Index 10
            elif i == 11:
                # leg_R.png: under kroppen (höger sida)
                screen.blit(hangman_images[i], (base_x + 140, base_y + 410))

            else:
                # Denna 'else' är för när errors är STÖRRE än antalet bilder
                screen.blit(hangman_images[-1], (base_x + 150, base_y + 80))
                break


# Funktion för att visa ordet
def get_display_word():
    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display += f"{letter}"
        else:
            display += "_ "
    return display.strip()


# Funktion för att rita spelskärmen
def draw_game():
    screen.fill(WHITE)  # Fills the screen with white

    # Ritar UI-elementen
    screen.blit(coin_bar_image, (50, 50))
    screen.blit(star_bar_image, (400, 50))
    screen.blit(level_bar_image, (700, 50))

    # Ritar boxen för input
    screen.blit(box_image, (450, 780))

    # Ritar input texten i boxen
    text_surface = font.render(player_input, True, BLACK)
    screen.blit(text_surface, (480, 800))

    # Visar ordet att gissa
    word_surface = font.render(get_display_word(), True, BLACK)
    screen.blit(word_surface, (400, 650))

    # Visar antal missar
    miss_surface = font.render(f"Missar: {misses}/{max_misses}", True, BLACK)
    screen.blit(miss_surface, (400, 700))

    # Ritar hangman
    #screen.blit(bottom_image, (350, 350))
    draw_hangman_progress(misses) # This is the fixed line

    # Ritar flygande stjärnor
    for star_data in animated_stars:
        screen.blit(star_image, star_data['pos'])   # Använd samma star_image
    
    # Ritar flygande mynt
    for coin_data in animated_coins:
        screen.blit(coin_image, coin_data['pos'])   # Använd samma coin_image

    # Ritar aktuell statistik för stjärnor och mynt
    stars_text = font_two.render(f"{player_stars}", True, BLACK)
    screen.blit(stars_text, (540, 70))  # Justera positionen för texten nära star_bar

    coins_text = font_two.render(f"{player_coins}", True, BLACK)
    screen.blit(coins_text, (190, 70))  # Justera positionen för texten nära coin_bar

    # Ritar ut level
    level_text = font_two.render(f"{player_level}", True, BLACK)
    screen.blit(level_text, (840, 70))  # Justera positionen för texten nära level_bar

    # Kontrollerar om spelet är över
    if misses >= max_misses:
        # Beräknar positionen för att centrera bilden
        image_x = (screen.get_width() - lose_image.get_width())
        image_y = (screen.get_height() - lose_image.get_height())
        screen.blit(lose_image, (image_x, image_y))
        # Text för att spela igen
        game_over_text = font.render("Tryck ENTER för att spela igen", True, BLACK)
        text_rect = game_over_text.get_rect(center=(screen.get_width() // 2, image_y + lose_image.get_height() + 20))
        screen.blit(game_over_text, text_rect)
    
    # Ett meddelande när man vinner
    elif all (letter in guessed_letters for letter in secret_word.upper()):
        # Laddar och ritar en "du vann"-bild här på liknande sätt
        win_image_x = (screen.get_width() - win_image.get_width())
        win_image_y = (screen.get_height() - win_image.get_height())
        screen.blit(win_image, (win_image_x, win_image_y))
        # Du kan också välja att rita en annan text här, t.ex. "Klicka för att spela igen"
        win_text = font.render("Grattis! Du vann! Tryck ENTER för att fortsätta till nästa ord", True, BLUE)
        win_text_rect = win_text.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2))
        screen.blit(win_text, win_text_rect)
        

# Funktion för att ta fram ett nytt ord 
def getRandomWord(wordDictionary):
    # Denna funktion returnerar en random string från listan med strängar
    wordIndex = random.randint(0, len(wordDictionary) - 1)
    return wordDictionary[wordIndex]


# Funktion för missade bokstäver
def displayBoard(missedLetters, correctLetters, secretWord):
    print()

    print('Missed letters:', end = ' ')
    for letter in missedLetters:    # För varje bokstav i missedLetters
        print(letter, end = ' ')    # Skriv ut bokstav och skapa en ny linje efter varje iteration 
    print()

    blanks = '_' * len(secretWord)

    for i in range(len(secretWord)): # Replace blanks with correctly guessed letters
        if secretWord[i] in correctLetters:
            blanks = blanks[:i] + secretWord[i] + blanks[i+1:]

    for letter in blanks:   # Show the secret word with spaces in between each letter
        print(letter, end = ' ')
    print()


def animate_object(current_pos, target_pos, speed):
    x, y = current_pos
    target_x, target_y = target_pos

    # Beräknar riktningsvektorn
    dx = target_x - x
    dy = target_y - y

    distance = pygame.math.Vector2(dx, dy).length() # Använd Pygame's vektor för att få längden

    if distance > speed:
        # Flyttar objektet mot målet
        direction_vector = pygame.math.Vector2(dx, dy).normalize()  # Normalisera för att få enhetsvektor
        new_x = x + direction_vector.x * speed
        new_y = y + direction_vector.y * speed
        return (new_x, new_y), False    # False = inte framme än
    
    else:
        # Objektet är tillräckligt nära målet
        return target_pos, True     # True = framme!
    
def level_up():
    global player_level
    player_level += 1

def award_stars_and_coins(win_type):
    global player_coins, player_stars, animated_stars, animated_coins

    if win_type == "letter_guess":
        # Logik för mynt vid korrekt bokstavsgissning
        target_coin_bar_pos = (50, 50)  # Positionen för coin_bar_image
        coin_spawn_x = 450 + (box_image.get_width() // 2)
        coin_spawn_y = 780 + (box_image.get_height() // 2)

        animated_coins.append({
            'initial_pos': (coin_spawn_x, coin_spawn_y),
            'pos': (coin_spawn_x, coin_spawn_y),
            'target': (target_coin_bar_pos[0] + 180, target_coin_bar_pos[1] + 30),
            'start_time': pygame.time.get_ticks(),
            'duration': 1000  # Animationstid i millisekunder (1 sekund)
        })
        # Mynten läggs till player_coins när animationen är klar, så ingen direkt ökning här

    elif win_type == "word_complete":
        # Logik för stjärnor vid komplett ord
        target_star_bar_pos = (400, 50) # Positionen för star_bar_image
        star_spawn_pos = (450, 600) # Exempel: Mitt på skärmen
        for _ in range(3):  # Skapa 3 stjärnor
            animated_stars.append({
                'initial_pos': (star_spawn_pos[0] + random.randint(-20, 20), star_spawn_pos[1] + random.randint(-20, 20)),
                'pos': (star_spawn_pos[0] + random.randint(-20, 20), star_spawn_pos[1] + random.randint(-20, 20)),
                'target': (target_star_bar_pos[0] + 180, target_star_bar_pos[1] + 30),
                'start_time': pygame.time.get_ticks(),
                'duration': 1500  # Längre animationstid för stjärnor
            })
            # Stjärnorna läggs till player_stars när animationen är klar, så ingen direkt ökning här



def reset_game():
    global misses, guessed_letters, secret_word, player_input, game_over, game_won
    global player_coins, player_stars, player_level, animated_stars, animated_coins

    # Tilldelar nya värden:
    misses = 0
    guessed_letters = []
    secret_word = getRandomWord(wordDictionary).upper() # Välj ett nytt hemligt ord och konvertera till versaler
    player_input = ""
    game_over = False
    game_won = False

    # animated_stars och animated_coins bör också tömmas för den nya rundan, men de behöver inte deklareras som globala igen eftersom de redan är globala
    # Rensar deras innehåll, tilldelar inte en ny lista
    animated_stars = [] # Töm listorna
    animated_coins = [] # Töm listorna

    print("\n--- Ny Hangman-runda startad! ---")
    #print(f"Nytt ord att gissa: {secret_word}") # Felsökningssyfte
                      
def run_game_logic():
    global current_level, is_game_over, generate_level

    if is_game_over:
        return
    
    if correct_guess == True:
        print("Congratulations! You guessed the correct letter!")
        current_level += 1
        generate_level(current_level)


running = True
misses = 0
secret_word = getRandomWord(wordDictionary).upper() # Initialize secret_word before the loop

while running:
    for event in pygame.event.get():
        # print(f"Got event: {event.type}") # Felsökningssyfte

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            # Hantera game reset om spelet är förlorat eller vunnet
            if game_over or game_won:
                if event.key == pygame.K_RETURN:
                    reset_game()
                # Om spelet är förlorat/vunnet vill vi inte processera andra key inputs för gissning
                # Så vi fortsätter till nästa event
                continue

            # Hantera normala key inputs (när spelet inte är förlorat/vunnet)
            if event.key == pygame.K_BACKSPACE:
                player_input = player_input[:-1]
            elif event.key == pygame.K_RETURN:
                guess = player_input.strip().upper()

                if len(guess) == 1 and guess.isalpha():
                    if guess not in guessed_letters:
                        guessed_letters.append(guess)
                        if guess in secret_word.upper():
                            # Korrekt gissning för en bokstav
                            award_stars_and_coins("letter_guess")
                            # Mynt animations-logik
                            target_coin_bar_pos = (50, 50)
                            coin_spawn_x = 450 + (box_image.get_width() // 2)
                            coin_spawn_y = 780 + (box_image.get_height() // 2)
                            animated_coins.append({
                                'initial_pos': (coin_spawn_x, coin_spawn_y),
                                'pos': (coin_spawn_x, coin_spawn_y),
                                'target': (target_coin_bar_pos[0] + 180, target_coin_bar_pos[1] + 30),
                                'start_time': pygame.time.get_ticks(),
                                'duration': 1000
                            })
                        else:
                            # Fel gissning på en bokstav
                            misses += 1

                elif len(guess) > 1 and guess.isalpha():
                    # Helordsgissning
                    if guess == secret_word.upper():
                        print("Rätt ord!")
                        game_won = True
                        level_up() # Levla up när man vinner ett ord
                        award_stars_and_coins("word_complete")  # <-- Vi flyttar detta nedan för att undvika dubbel triggning
                        # Stjärnanimations logik (för vinst på ordet)
                        target_star_bar_pos = (700, 50)
                        star_spawn_pos = (450, 600)
                        for _ in range(3):
                            animated_stars.append({
                                'initial_pos': (star_spawn_pos[0] + random.randint(-20, 20), star_spawn_pos[1] + random.randint(-20, 20)),
                                'pos': (star_spawn_pos[0] + random.randint(-20, 20), star_spawn_pos[1] + random.randint(-20, 20)),
                                'target': (target_star_bar_pos[0] + 180, target_star_bar_pos[1] + 30),
                                'start_time': pygame.time.get_ticks(),
                                'duration': 1500
                            })
                    else:
                        misses += 1 # Fel helordsgissning

                player_input = "" # Rensa input efter att ha processat gissning

            else: # Om det är en vanlig tangenttryckning (inte Backspace eller Enter)
                if event.unicode.isalpha():
                    player_input += event.unicode.upper()

    # Animations update logik (utanför event loopen, men inuti main game loop)
    # Detta ser till att animationerna fortsätter även om inga event sker
    new_animated_stars = []
    for star_data in animated_stars:
        current_pos, target_pos, start_time, duration = star_data['pos'], star_data['target'], star_data['start_time'], star_data['duration']
        elapsed_time = pygame.time.get_ticks() - start_time
        progress = min(1.0, elapsed_time / duration)

        if progress < 1.0:
            start_x, start_y = star_data['initial_pos']
            target_x, target_y = target_pos
            start_vec = pygame.math.Vector2(start_x, start_y)
            target_vec = pygame.math.Vector2(target_x, target_y)
            current_vec = start_vec.lerp(target_vec, progress)
            star_data['pos'] = (current_vec.x, current_vec.y)
            new_animated_stars.append(star_data)
        else:
            player_stars += 1
    animated_stars = new_animated_stars

    new_animated_coins = []
    for coin_data in animated_coins:
        current_pos, target_pos, start_time, duration = coin_data['pos'], coin_data['target'], coin_data['start_time'], coin_data['duration']
        elapsed_time = pygame.time.get_ticks() - start_time
        progress = min(1.0, elapsed_time / duration)

        if progress < 1.0:
            start_x, start_y = coin_data['initial_pos']
            target_x, target_y = target_pos
            start_vec = pygame.math.Vector2(start_x, start_y)
            target_vec = pygame.math.Vector2(target_x, target_y)
            current_vec = start_vec.lerp(target_vec, progress)
            coin_data['pos'] = (current_vec.x, current_vec.y)
            new_animated_coins.append(coin_data)
        else:
            player_coins += 1
    animated_coins = new_animated_coins

    draw_game()

    # Kontrollera ifall det är game over eller vinst villkor efter drawing
    if misses >= max_misses and not game_over:
        print("Rundan är över! Du förlorade. Ordet var:", secret_word)
        game_over = True
    # `game_won` kollen bör endast hända ifall spelet inte redan är över genom missar
    elif not game_over and all(letter in guessed_letters for letter in secret_word.upper()):
        if not game_won: # Säkerställer att detta endast triggas en gång per vinst
            print("Grattis! Du har gissat hela ordet!")
            game_won = True
            level_up()
            award_stars_and_coins("word_complete")
            # level_up och star animation för att vinna ordet hanteras nu inuti event.key == pygame.K_RETURN-blocket för gissning av hela ordet
            # Om du vill att den ska utlösas oavsett hur ordet avslutades (t.ex. den sista gissade bokstaven) skulle du flytta player_level += 1 och
            # stjärnanimationslogiken hit
            # Just nu är intentionen att koppla det till en korrekt helords-gissning

    pygame.display.flip()

pygame.quit()
sys.exit()
