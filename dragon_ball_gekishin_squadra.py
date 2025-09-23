print(r'''
  __
  |  ""--.--.._                                             __..    ,--.
  |       `.   "-.'""\_...-----..._   ,--. .--..-----.._.""|   |   /   /
  |_   _    \__   ).  \           _/_ |   \|  ||  ..    >  `.  |  /   /
    | | `.   ._)  /|\  \ .-"""":-"   "-.   `  ||  |.'  ,'`. |  |_/_  /
    | |_.'   |   / ""`  \  ===/  ..|..  \     ||      < ""  `.  "  |/__
    `.      .    \ ,--   \-..-\   /"\   /     ||  |>   )--   |    /    |
     |__..-'__||__\   |___\ __.:-.._..-'_|\___||____..-/  |__|--""____/
                           _______________________
                          /                      ,'
                         /      ___            ,'
                        /   _.-'  ,'        ,-'   /
                       / ,-' ,--.'        ,'   .'/ 
                      /.'     `.         '.  ,' /
                     /      ,-'       ,"--','  /
                          ,'        ,'  ,'    /
                         ,-'      ,' .-'     /
                      ,-'                   /
                    ,:_____________________/

    ____________________________________________________________________
 / \-----     ---------  -----------     -------------- ------    ----\
 \_/__________________________________________________________________/
 |~ ~~ ~~~ ~ ~ ~~~ ~ _____.----------._ ~~~  ~~~~ ~~   ~~  ~~~~~ ~~~~|
 |  _   ~~ ~~ __,---'_       "         `. ~~~ _,--.  ~~~~ __,---.  ~~|
 | | \___ ~~ /      ( )   "          "   `-.,' (') \~~ ~ (  / _\ \~~ |
 |  \    \__/_   __(( _)_      (    "   "     (_\_) \___~ `-.___,'  ~|
 |~~ \     (  )_(__)_|( ))  "   ))          "   |    "  \ ~~ ~~~ _ ~~|
 |  ~ \__ (( _( (  ))  ) _)    ((     \\//    " |   "    \_____,' | ~|
 |~~ ~   \  ( ))(_)(_)_)|  "    ))    //\\ " __,---._  "  "   "  /~~~|
 |    ~~~ |(_ _)| | |   |   "  (   "      ,-'~~~ ~~~ `-.   ___  /~ ~ |
 | ~~     |  |  |   |   _,--- ,--. _  "  (~~  ~~~~  ~~~ ) /___\ \~~ ~|
 |  ~ ~~ /   |      _,----._,'`--'\.`-._  `._~~_~__~_,-'  |H__|  \ ~~|
 |~~    / "     _,-' / `\ ,' / _'  \`.---.._          __        " \~ |
 | ~~~ / /   .-' , / ' _,'_  -  _ '- _`._ `.`-._    _/- `--.   " " \~|
 |  ~ / / _-- `---,~.-' __   --  _,---.  `-._   _,-'- / ` \ \_   " |~|
 | ~ | | -- _    /~/  `-_- _  _,' '  \ \_`-._,-'  / --   \  - \_   / |
 |~~ | \ -      /~~| "     ,-'_ /-  `_ ._`._`-...._____...._,--'  /~~|
 | ~~\  \_ /   /~~/    ___  `---  ---  - - ' ,--.     ___        |~ ~|
 |~   \      ,'~~|  " (o o)   "         " " |~~~ \_,-' ~ `.     ,'~~ |
 | ~~ ~|__,-'~~~~~\    \"/      "  "   "    /~ ~~   O ~ ~~`-.__/~ ~~~|
 |~~~ ~~~  ~~~~~~~~`.______________________/ ~~~    |   ~~~ ~~ ~ ~~~~|
 |____~jrei~__~_______~~_~____~~_____~~___~_~~___~\_|_/ ~_____~___~__|
 / \----- ----- ------------  ------- ----- -------  --------  -------\
 \_/__________________________________________________________________/
 
                    `\-.   `
                      \ `.  `
                       \  \ |
              __.._    |   \.       
       ..---~~     ~ . |    Y
         ~-.          `|    |
            `.               `~~--.
              \                    ~.
               \                     \__. . -- -  .
         .-~~~~~      ,    ,            ~~~~~~---...._
      .-~___        ,'/  ,'/ ,'\          __...---~~~
            ~-.    /._\_( ,(/_. 7,-.    ~~---...__
           _...>-  P""6=`_/"6"~   6)    ___...--~~~
            ~~--._ \`--') `---'   9'  _..--~~~
                  ~\ ~~/_  ~~~   /`-.--~~
                    `.  ---    .'   \_
                      `. " _.-'     | ~-.,-------._
                  ..._../~~   ./       .-'    .-~~~-.
            ,--~~~ ,'...\` _./.----~~.'/    /'       `-
        _.-(      |\    `/~ _____..-' /    /      _.-~~`.
       /   |     /. ^---~~~~       ' /    /     ,'  ~.   \
      (    /    (  .           _ ' /'    /    ,/      \   )
      (`. |     `\   - - - - ~   /'      (   /         .  |
       \.\|       \            /'        \  |`.           / 
       /.'\\      `\         /'           ~-\         .  /\
      /,   (        `\     /'                `.___..-      \
     | |    \         `\_/'                  //      \.     |
     | |     |                             /' |       |     |
''')
print("Dragon Ball Gekishin Squadra.")
print("Your mission is to pick up the Dragon Ball.")

pick_character = input("Choose your Dragon Ball Characters: Goku(Damage) Vegeta(Tank) Gohan(Roam) Trunks(Initiator) Piccolo(Support) ")

# todo: first objective is to pick the character
if pick_character.lower() == "goku":
    print(f"You chose: {pick_character}")
    print("You choose Goku, now pick your lane for the battlefield!")
elif pick_character.lower() == "vegeta":
    print(f"You chose: {pick_character}")
    print("You choose Vegeta, now pick your lane for the battlefield!")
elif pick_character.lower() == "gohan":
    print(f"You chose: {pick_character}")
    print("You choose Gohan, now pick your lane for the battlefield!")
elif pick_character.lower() == "trunks":
    print(f"You chose: {pick_character}")
    print("You choose Trunks, now pick your lane for the battlefield!")
elif pick_character.lower() == "piccolo":
    print(f"You chose: {pick_character}")
    print("You choose Piccolo, now pick your lane for the battlefield!")
else:
    print(f"> You typed: {pick_character}")
    print("Please pick your character to begin the game!")

pick_lane = input("Choose your area for battle! type Top Lane -- Bottom Lane -- Roaming ")

# todo: second objective is to choose the lane for battle
if pick_lane.lower() == "top lane":
    print(f"You chose: {pick_lane}")
    if pick_character.lower() == "vegeta":
        print("Vegeta is the best character to battle in this lane!")
    elif pick_character.lower() == "gohan":
        print("Gohan can gank Top Laner to push the battle for victory!")
    elif pick_character.lower() == "trunks":
        print("Trunks is the best character to initiate battle for Top Lane!")
    else:
        print("Pick your Character based on the recommendation lane!")
elif pick_lane.lower() == "bottom lane":
    print(f"You chose: {pick_lane}")
    if pick_character.lower() == "goku":
        print("Goku is the best character to battle in this lane!")
    elif pick_character.lower() == "piccolo":
        print("Piccolo is versatile character to battle in both lane!")
    elif pick_character.lower() == "gohan":
        print("Gohan can gank Bottom Laner to push the battle for victory!")
    else:
        print("Pick your Character based on the recommendation lane!")
elif pick_lane.lower() == "roaming":
    print(f"You chose: {pick_lane}")
    if pick_character.lower() == "gohan":
        print("Gohan is the best character to roam in both lane!")
    if pick_character.lower() == "trunks":
        print("Trunks is a good character to roam for substitute!")
    else:
        print("Pick your Character based on the recommendation lane!")
else:
    print(f"> You typed: {pick_lane}")
    print("Please pick your character to begin the game!")

intense_battle = input("You are in the battle! type Attack -- Defend -- Fallback ")

# todo: third objective is to battle and reach the Dragon Ball Core
if intense_battle.lower() == "attack":
    print(f"You chose: {intense_battle}")
    if pick_character.lower() == "goku":
        print("Attack the God of Destruction's site to infiltrate the Dragon Ball Core!")
    elif pick_character.lower() == "vegeta":
        print("Defend the attacker while attacking the God of Destruction's site!")
    elif pick_character.lower() == "gohan":
        print("Backup either Bottom Lane or Top Lane while attacking and/or defend the attacker!")
    elif pick_character.lower() == "trunks":
        print("Backup either Bottom Lane or Top Lane while attacking and/or defend the attacker!")
    elif pick_character.lower() == "piccolo":
        print("Defend either the attacker/initiator/roamer for extra buff to attack the God of Destruction's site!")
elif intense_battle.lower() == "defend":
    print(f"You chose: {intense_battle}")
    if pick_character.lower() == "goku":
        print("Defend by farming an NPC to earn more EXP and build more damage!")
    elif pick_character.lower() == "vegeta":
        print("Defend by farming an NPC to earn more EXP and build more Defense and Damage")
    elif pick_character.lower() == "gohan":
        print("Defend by farming an NPC to earn more EXP and build more Power to Roaming or backup either Bottom Lane or Top Lane")
    elif pick_character.lower() == "trunks":
        print("Defend by farming an NPC to earn more EXP and build more Power to Roaming or backup either Bottom Lane or Top Lane")
    elif pick_character.lower() == "piccolo":
        print("Defend by farming an NPC to earn more EXP and build more Power to Support Bottom Lane or Top Lane")
elif intense_battle.lower() == "fallback":
    print(f"You chose: {intense_battle}")
    if pick_character.lower() == "goku":
        print("Heal at the base then go back to the Bottom Lane for battle!")
    elif pick_character.lower() == "vegeta":
        print("Heal at the base then go back to the Top Lane for battle!")
    elif pick_character.lower() == "gohan":
        print("Heal at the base then go back to battlefield for empowered your team!")
    elif pick_character.lower() == "trunks":
        print("Heal at the base then go back to battlefield for empowered either Bottom Lane or Top Lane")
    elif pick_character.lower() == "piccolo":
        print("Heal at the base then go back to battlefield for support the team war")
else:
    print(f"> You typed: {intense_battle}")
    print("Please decide a movement to begin the battle!")

final_step = input("Initiate the base for Dragon Ball! type Attack -- Fallback ")

# todo: final objective is to attack the Dragon Ball Core
if final_step.lower() == "attack":
    print(f"You chose: {final_step}")
    if pick_character.lower() in ["goku", "vegeta", "gohan", "trunks", "piccolo"]:
        print("You attack the Dragon Ball Core and obtained the Dragon Ball, you win the game!")
else:
    print(f"> You typed: {final_step}")
    print("You back down from the attack, you lose the game!")
