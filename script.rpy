# ========================================
# INITIALIZATION
# ========================================
init python:
    import os
    import random

    try:
        cache_dir = os.path.join(config.gamedir, "../cache")
        if os.path.exists(cache_dir):
            import shutil
            shutil.rmtree(cache_dir)
    except:
        pass

    player_name = ""

    # List of possible cipher questions and their answers
    cipher_questions = [
        ("Uijt jt b uftu.", "This is a test."),
        ("Xfmdpnf up uif hbnf.", "Welcome to the game."),
        ("Zpv bsf b efufdujwf.", "You are a detective."),
        ("Uif djuz ofwfs tmffqt.", "The city never sleeps."),
        ("Fwfsz tfdsfu ibt b qsjdf.", "Every secret has a price.")
    ]
    exam_attempts = 0

# ========================================
# CUSTOM INPUT SCREEN FOR EXAM (ERROR CORRECTED)
# ========================================
screen exam_input_screen(question_text):
    modal True # This prevents clicking on things behind the input box

    frame:
        # This creates a centered box with a fixed width
        xalign 0.5
        yalign 0.45
        xsize 950 # Adjust this width as needed for your game's resolution
        padding (25, 25)

        vbox:
            spacing 20

            # The question text passed to the screen
            text question_text xalign 0.5

            # *** THIS IS THE CORRECTED LINE ***
            # Added 'default ""' to ensure the 'player_answer' variable exists immediately.
            input id "player_answer" default "" length 50 xalign 0.5

            # The action now directly returns the 'player_answer' variable from the screen's scope.
            textbutton "Submit" action Return(player_answer) xalign 0.5

# ========================================
# CHARACTER TRANSFORMS
# ========================================
transform dim_character:
    alpha 0.5

transform bright_character:
    alpha 1.0

transform character_enter:
    yalign 1.0
    alpha 0.0
    easein 0.5 alpha 1.0

transform character_exit:
    alpha 1.0
    easeout 0.5 alpha 0.0

# --- Base Positions (Adjusted for better spacing and increased size) ---
transform character_left:
    xalign 0.15
    yalign 1.0
    zoom 0.9

transform character_center:
    xalign 0.5
    yalign 1.0
    zoom 0.9

transform character_right:
    xalign 0.85
    yalign 1.0
    zoom 0.9

# --- Combined Bright/Dim Position Transforms (Adjusted for increased size) ---
transform character_dim_left:
    xalign 0.15
    yalign 1.0
    zoom 0.9
    alpha 0.5

transform character_bright_left:
    xalign 0.15
    yalign 1.0
    zoom 0.9
    alpha 1.0

transform character_dim_center:
    xalign 0.5
    yalign 1.0
    zoom 0.9
    alpha 0.5

transform character_bright_center:
    xalign 0.5
    yalign 1.0
    zoom 0.9
    alpha 1.0

transform character_dim_right:
    xalign 0.85
    yalign 1.0
    zoom 0.9
    alpha 0.5

transform character_bright_right:
    xalign 0.85
    yalign 1.0
    zoom 0.9
    alpha 1.0

# ========================================
# CHARACTER IMAGES (Simplified)
# ========================================
image mark = "images/characters/mark.png"
image nathan = "images/characters/nathan.png"
image wilson = "images/characters/wilson.png"
image enrico = "images/characters/enrico.png"
image jhonny = "images/characters/jhonny.png"
image arthur = "images/characters/arthur.png"
image julia = "images/characters/julia.png"
image staff = "images/characters/staff.png"
image nolan = "images/characters/nolan.png"
image geppeto = "images/characters/geppeto.png"
image arlecchino = "images/characters/arlecchino.png"
image evelyn = "images/characters/evelyn.png"
image simon = "images/characters/simon.png"
image robert = "images/characters/robert.png"
image james = "images/characters/james.png"
## Video file definitions (add at top of your script.rpy or definitions file)
define video_passed = "videos/detective_exam_passed.webm"
define video_failed = "videos/detective_exam_failed.webm"
# ========================================
# BACKGROUND IMAGES
# ========================================
image bg act1_image = Transform("images/bg_ACT1.png", zoom=1.5)
image bg act2_image = Transform("images/bg_ACT2.png", zoom=1.5)
image bg act3_image = Transform("images/bg_ACT3.png", zoom=1.5)
image bg act4_image = Transform("images/bg_ACT4.png", zoom=1.5)
image bg final_image = Transform("images/bg_the_show.png", zoom=1.5)
image bg rain_morning = Transform("images/bg_rainy_morning.png", zoom=1.5)
image bg policestation = Transform("images/bg_policestation.png", zoom=1.5)
image bg crime_scene_ext = Transform("images/bg_abandoned_ext.png", zoom=1.5)
image bg crime_scene_int = Transform("images/bg_abandoned_int.png",zoom=1.5)
image bg chief_office = Transform("images/bg_chiefroom.png", zoom=1.5)
image bg autopsy_room = Transform("images/bg_autopsy.png", zoom=1.5)
image bg victims_house = Transform("images/bg_victimhouse.png", zoom=1.5)
image bg victims_house_int = Transform("images/bg_victimhouse_int.png", zoom=1.5)
image bg study_room = Transform("images/bg_study.png", zoom=1.5)
image bg bedroom = Transform("images/bg_bedroom.png", zoom=1.5)
image bg livingroom = Transform("images/bg_livingroom.png", zoom=1.5)
image bg interrogation_room = Transform("images/bg_interrogation.png", zoom=1.5)
image bg rainy_street = Transform("images/bg_rainy_street.png", zoom=1.5)
image bg opera_house = Transform("images/bg_opera_house.png", zoom=1.5)
image bg opera_stage = Transform("images/bg_opera_stage.png", zoom=1.5)
image bg opera_corridor = Transform("images/bg_opera_corridor.png", zoom=1.5)
image bg museum_ext = Transform("images/bg_museum_ext.png", zoom=1.5)
image bg museum_int = Transform("images/bg_museum_int.png", zoom=1.5)
image bg forensic_museum = Transform("images/bg_forensic_museum.png", zoom=1.5)
image bg nolan_house = Transform("images/bg_nolan_house.png", zoom=1.5)
image bg nolan_livingroom = Transform("images/bg_nolan_livingroom.png", zoom=1.5)
image bg nolan_livingroom_blurred = Transform("images/bg_nolan_livingroom_blurred.png", zoom=1.5)
image bg police_station_front = Transform("images/bg_police_station_front.png", zoom=1.5)
image bg evelyn_house = Transform("images/bg_evelyn_house.png", zoom=1.5)
image bg evelyn_livingroom = Transform("images/bg_evelyn_livingroom.png", zoom=1.5)
image bg orphanage_ext = Transform("images/bg_orphanage_ext.png", zoom=1.5)
image bg orphanage_int = Transform("images/bg_orphanage_int.png", zoom=1.5)
image bg robert_house_ext = Transform("images/bg_robert_house_ext.png", zoom=1.5)
image bg robert_house_int = Transform("images/bg_robert_house_int.png", zoom=1.5)
image bg robert_bedroom = Transform("images/bg_robert_bedroom.png", zoom=1.5)
image bg street_day_rainy = Transform("images/bg_rainy_street.png", zoom=1.5)
image bg crimescene_start = Transform("images/bg_crime_scene.png",zoom=1.5)
image bg crimescene = Transform("images/bg_crime_scene_hall.png",zoom=1.5)
image bg alrecchino_show = Transform("images/bg_arlecchino_show.png",zoom=1.5)
image bg arlecchino_clue = Transform("images/bg_arlecchino_clue.png",zoom=1.5)


# --- EVIDENCE ---
image evidence_note = "images/evidence_note.png"
image evidence_watch = "images/evidence_watch.png"
image evidence_watch_opened = "images/evidence_watch_opened.png"
image evidence_music_note = "images/evidence_music_sheet.png"
image evidence_bloodstain = "images/evidence_blood.png"
image evidence_geppeto = "images/geppeto_photo.png"
image evidence_real = "images/geppeto_real.png"
image evidence_arlecchino_drawing = "images/old_pic.png"



# ========================================
# CHARACTERS
# ========================================
define mark = Character("Mark Torres", color="#6A9FB5")
define nathan = Character("[player_name]", color="#D17D7D")
define wilson = Character("Dr. Wilson", color="#9999CC")
define enrico = Character("Chief Enrico", color="#AABBAA")
define phone = Character("Phone", color="#999999")
define narrator = Character(None, what_color="#AAAAAA")
define jhonny = Character("Jhonny Maguire", color="#BBAACC")
define arthur = Character("Arthur Leywin", color="#CCAABB")
define julia = Character("Julia Mendez", color="#CC8899")
define staff = Character("Museum Staff", color="#BBBB88")
define nolan = Character("Nolan Graves", color="#BBBB77")
define Geppeto = Character("Geppeto", color="#BDC3C7")
define Arlecchino = Character("Arlecchino", color="#F39C12")
define evelyn = Character("Evelyn Keyes", color="#8FB4C9")
define simon = Character("Simon Sinners", color="#C38D94")
define robert = Character("Robert Berdella", color="#7D8B8F")
define james = Character("James A. Johnston", color="#8A7BA1")


# ========================================
# VARIABLES
# ========================================
default note_later = False
default found_all_clues = False
define phonering = "audio/phonering.mp3"
define tick_clock = "audio/ticking_clock.mp3"

# ========================================
# CHARACTER DISPLAY FUNCTIONS (Corrected)
# ========================================
init python:
    # Dictionary to track character positions
    character_positions = {}
    
    def show_character_speaking(speaker_name):
        """Show character as speaking (bright) and dim others"""
        speaker_lower = speaker_name.lower()
        
        # Apply transforms based on current positions
        for char_name, position in character_positions.items():
            if char_name == speaker_lower:
                if position == "left":
                    renpy.show(char_name, at_list=[character_bright_left])
                elif position == "center":
                    renpy.show(char_name, at_list=[character_bright_center])
                elif position == "right":
                    renpy.show(char_name, at_list=[character_bright_right])
            else:
                if position == "left":
                    renpy.show(char_name, at_list=[character_dim_left])
                elif position == "center":
                    renpy.show(char_name, at_list=[character_dim_center])
                elif position == "right":
                    renpy.show(char_name, at_list=[character_dim_right])
    
    def show_char_at_position(char_name, position):
        """Show character at specific position, animate them in, and track the position."""
        char_lower = char_name.lower()
        character_positions[char_lower] = position
        
        if position == "left":
            renpy.show(char_lower, at_list=[character_left, character_enter])
        elif position == "center":
            renpy.show(char_lower, at_list=[character_center, character_enter])
        elif position == "right":
            renpy.show(char_lower, at_list=[character_right, character_enter])

    def remove_character_tracking(char_name):
        """Removes a character from the position tracking dictionary."""
        char_lower = char_name.lower()
        if char_lower in character_positions:
            del character_positions[char_lower]

# ========================================
# START GAME
# ========================================
label start:
    
    # ADDED: Background for name input
    scene bg rain_morning with fade
    
    # Ask for player name before the title card
    $ player_name = renpy.input("What is your name?", "", length=20)
    $ player_name = player_name.strip()
    if not player_name:
        $ player_name = "Nathan"

   

    # ADDED: Welcome splash screen
    scene black with fade
    show text "Welcome to the test" at truecenter with dissolve
    $ renpy.pause(2.5)
    hide text with dissolve

    jump detective_exam

# ========================================
# DETECTIVE EXAM (FULLY CORRECTED)
# ========================================
label detective_exam:
    # Background for the exam
    scene bg interrogation_room with fade
    
    # Initialize exam variables
    $ exam_attempts = 0
    
    # Choose a random question ONCE per game session
    $ question, answer = renpy.random.choice(cipher_questions)
    
    # Display initial instructions
    narrator "Welcome to the Detective Cipher Exam. You have 3 attempts to decode the cipher."
    narrator "Good luck, detective."
    
    # Main exam loop
    while exam_attempts < 3:
        # Get player input using the new custom screen
        $ question_prompt = "Decode the following cipher:\n\n[question]"
        call screen exam_input_screen(question_prompt)
        # The result from the screen is stored in the special '_return' variable
        $ player_answer = _return

        # Also, to prevent a crash if the user right-clicks to exit the screen,
        # we check if the result is 'None' and replace it with an empty string.
        if player_answer is None:
            $ player_answer = ""
        
        # Check if the player's answer is correct
        if player_answer.strip().lower() == answer.lower():
            # SUCCESS: Play passed video and continue game
            narrator "Excellent work, detective! You've cracked the code."
            $ renpy.movie_cutscene(video_passed)
            jump act1_the_hollow_hour # Jump to the start of the game
        else:
            # INCORRECT: Increment attempts and notify player
            $ exam_attempts += 1
            if exam_attempts < 3:
                narrator "Incorrect. You have [3 - exam_attempts] attempts remaining."
                narrator "Think carefully about the pattern in the cipher."
            else:
                # This is the final attempt, will exit loop and fail
                narrator "I'm sorry, but that's incorrect."
    
    # FAILURE: All attempts used, play failed video and quit
    narrator "You've failed the detective exam. Better luck next time."
    $ renpy.movie_cutscene(video_failed)
    
    # This return statement ends the game immediately after failure.
    return

# ========================================
# ACT 1: THE HOLLOW HOUR
# ========================================
label act1_the_hollow_hour:
    # Now show the Act 1 title card
    show bg act1_image with fade
    $ renpy.pause(2.5)
    hide bg act1_image with fade
    $ renpy.pause(0.5)

    scene bg policestation with fade
    narrator "Congratulations on passing the exam, detective. Your first case awaits..."
    # Continue with your game story here
    play music "audio/bgm_police_office.ogg" loop
    $ show_char_at_position("mark",  "left")
    $ show_char_at_position("nathan",  "right")
    
    $ show_character_speaking("mark")
    mark "(yawning) Damn... too early for this."
    narrator "The room hums with the flickering lights above. The smell of stale coffee permeates the air."

    narrator "The phone rings. A shrill interruption in the quiet morning."
    queue sound phonering loop

    menu:
        "Pick up the call":
            stop sound
            $ show_character_speaking("mark")
            mark "(picks up the phone)"
            phone "Dispatch here. Body found at Harrow Street. Anonymous tip."
            $ show_character_speaking("mark")
            mark "ID?"
            phone "Former City Councilwoman Deborah Cadman."
            $ show_character_speaking("mark")
            mark "Cadman? She vanished months ago."
            phone "Teenagers stumbled in before school. They called it in."
            $ show_character_speaking("mark")
            mark "Got it."

    $ show_character_speaking("mark")
    mark "[player_name]! Wake up. We've got a situation."
    $ show_character_speaking("nathan")
    nathan "You know I don't do mornings, Mark."
    $ show_character_speaking("mark")
    mark "Trust me, this one's different. Councilwoman Cadman. Dead. Posed like a puppet."
    $ show_character_speaking("nathan")
    nathan "...Alright. Grab the keys. Let's move."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")

    # --- CRIME SCENE ---
    scene bg crime_scene_ext with fade
    play music "audio/bgm_crimescene.ogg" loop
    narrator "7:42 AM — Harrow Street Warehouse"
    narrator "Rain falls steadily as flashing blue lights reflect off wet pavement."

    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")

    $ show_character_speaking("mark")
    mark "That must be the kids who found her. They look shaken."
    $ show_character_speaking("nathan")
    nathan "Leave them. Scene first."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")

    scene bg crime_scene_int
    narrator "Inside the dim warehouse, dust hangs in the air. A spotlight cuts through the darkness."
    narrator "Deborah Cadman's body is posed upright — addressing an invisible audience."
    
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    
    $ show_character_speaking("nathan")
    nathan "...What the hell?"
    $ show_character_speaking("mark")
    mark "Threads. Holding her like a marionette."

    menu:
        "Examine the body":
            $ show_character_speaking("nathan")
            nathan "Threads cut into flesh. She wasn't just displayed. They're tight."
            jump forensics_info
        "Talk to forensics":
            jump forensics_info

label forensics_info:
    $ show_char_at_position("wilson", "center")
    $ show_character_speaking("wilson")
    wilson "Detectives."
    $ show_character_speaking("mark")
    mark "Wilson. Give me something."
    $ show_character_speaking("wilson")
    wilson "Asphyxiation. Possibly from those threads. No wounds. No blood. It's staged."
    $ show_character_speaking("nathan")
    nathan "Sterile. Like an art piece."
    $ show_character_speaking("wilson")
    wilson "Exactly."
    $ show_character_speaking("mark")
    mark "Is there anything found near her?"
    $ show_character_speaking("wilson")
    wilson "No, not even a blood drop."
    $ show_character_speaking("mark")
    mark "This goes nowhere. Anything else?"
    $ show_character_speaking("wilson")
    wilson "Sadly no. I'll report after autopsy."
    $ show_character_speaking("mark")
    mark "Alright."

    hide wilson at character_exit
    $ remove_character_tracking("wilson")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    
    scene bg crime_scene_ext with fade
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("jhonny", "center")
    $ show_char_at_position("arthur", "right")
    narrator "Mark questions the kids under a tarp."
    $ show_character_speaking("mark")
    mark "How did you both end up here?"
    $ show_character_speaking("jhonny")
    jhonny "We... just exploring. People say it's haunted."
    $ show_character_speaking("mark")
    mark "Who saw the body first?"
    $ show_character_speaking("jhonny")
    jhonny "We both did."
    $ show_character_speaking("mark")
    mark "What's your name?"
    $ show_character_speaking("jhonny")
    jhonny "Jhonny... Jhonny Maguire."
    $ show_character_speaking("mark")
    mark "Alright, what's your name?"
    $ show_character_speaking("arthur")
    arthur "It's Arthur, Arthur Leywin."
    $ show_character_speaking("arthur")
    arthur "We swear we didn't touch anything. She was just... there. Hanging."
    $ show_character_speaking("mark")
    mark "You did the right thing calling it in."

    hide jhonny at character_exit
    $ remove_character_tracking("jhonny")
    hide arthur at character_exit
    $ remove_character_tracking("arthur")
    
    $ show_char_at_position("nathan", "right")
    $ show_char_at_position("wilson", "center")

    $ show_character_speaking("wilson")
    wilson "Detective. Found this note."
    menu:
        "Read it now":
            show evidence_note at truecenter
            $ renpy.pause(2.5)
            $ show_character_speaking("nathan")
            nathan "'Oblivion claims the actors, but the stage still whispers their lies.'"
            hide evidence_note
        "Read later":
            $ note_later = True

    $ show_character_speaking("nathan")
    nathan "A pocket watch. Frozen at 1:40."
    show evidence_watch at truecenter
    $ renpy.pause(2.0)
    hide evidence_watch

    hide wilson at character_exit
    $ remove_character_tracking("wilson")

    # --- BACK TO STATION ---
    scene bg chief_office with fade
    stop music fadeout 2.0
    play music "audio/bgm_police_office.ogg" loop

    $ show_char_at_position("enrico", "center")
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")


    if note_later:
        $ show_character_speaking("mark")
        mark "[player_name]. Read the note."
        show evidence_note at truecenter
        $ renpy.pause(2.5)
        $ show_character_speaking("nathan")
        nathan "'Oblivion claims the actors...'"
        hide evidence_note

    $ show_character_speaking("enrico")
    enrico "Cadman was a big name. Solve this fast."
    $ show_character_speaking("nathan")
    nathan "This wasn't random. Someone staged her like a performance."
    $ show_character_speaking("enrico")
    enrico "Then find who. Look for anyone theatrical, obsessive, artistic."
    narrator "The paper's words echo in [player_name]'s mind."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    hide enrico at character_exit
    $ remove_character_tracking("enrico")

    stop music fadeout 2.0
    jump act2_start

# ========================================
# ACT 2 START
# ========================================
label act2_start:

    scene black
    show bg act2_image with fade
    $ renpy.pause(2.5)
    hide bg act2_image with fade

    # AUTOPSY
    scene bg autopsy_room with fade
    play music "audio/bgm_autopsy.ogg" loop
    $ show_char_at_position("wilson", "center")
    $ show_character_speaking("wilson")
    wilson "Threads cut deep post-mortem to hold posture. Whoever staged this didn’t just kill him… they wanted him displayed."
    wilson "Note the joints—elbows and knees locked unnaturally. Precision, but not haste. Almost surgical."
    show evidence_watch at truecenter
    $ renpy.pause(3.0)
    hide evidence_watch
    $ show_character_speaking("wilson")
    wilson "And here—this pocket watch. Cracked face. Blood seeped into the gears. Stopped at exactly 1:42 PM."
    wilson "Not by accident. Whoever placed it wanted us to see that frozen time. A message… not a clue."
    $ show_character_speaking("wilson")
    wilson "Inside the casing, a note carefully folded. Not rushed. Written in deliberate, elegant strokes."
    wilson "{i}'Act Two begins where the curtains never close.'{/i}"
    wilson "He’s treating this like theater. Every corpse is a performance, every object a prop."
    $ show_character_speaking("wilson")
    wilson "Detectives… he isn’t just taunting. He’s scripting. And we? We’re being forced into his play."
    hide wilson at character_exit
    $ remove_character_tracking("wilson")

    # DRIVE TO HOUSE
    scene bg rainy_street with fade
    narrator "Destination: Deborah Cadman's home."

    # --- HOUSE SEARCH ---
    scene bg victims_house with fade
    play music "audio/bgm_investigation.ogg" loop
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    
    $ show_character_speaking("mark")
    mark "Here we are. Deborah Cadman's house."
    $ show_character_speaking("nathan")
    nathan "You sure we can go in without a warrant?"
    $ show_character_speaking("mark")
    mark "Chief cleared it. Family gave consent. We're fine."
    $ show_character_speaking("nathan")
    nathan "Still feels like crossing a line."
    $ show_character_speaking("mark")
    mark "So does leaving a killer free. Let's move."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")

    scene bg victims_house_int with fade
    narrator "The interior is spotless. Too spotless. Like someone curated a life for display."
    $ evidence_list = []
    $ explored_study = False
    $ explored_bedroom = False
    $ explored_livingroom = False

label house_search:
    if explored_study and explored_bedroom and explored_livingroom:
        if len(evidence_list) == 3:
            $ found_all_clues = True
        jump house_search_complete

    menu:
        "Search the study" if not explored_study:
            $ explored_study = True
            scene bg study_room with fade
            narrator "The study smells of old ink and regret. On the desk, a framed photo from a theater fundraiser."
            $ evidence_list.append("Framed Photo")
            jump back_to_house

        "Search the bedroom" if not explored_bedroom:
            $ explored_bedroom = True
            scene bg bedroom with fade
            narrator "The bedroom whispers silence. Jewelry box on the dresser... with one slot empty."
            $ evidence_list.append("Empty Jewelry Slot")
            jump back_to_house

        "Search the living room" if not explored_livingroom:
            $ explored_livingroom = True
            scene bg livingroom with fade
            narrator "The living room walls hold a story. Playbills scattered — all for 'The Marionette Hall.'"
            $ evidence_list.append("Playbills")
            jump back_to_house

label back_to_house:
    scene bg victims_house_int with fade
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    $ show_character_speaking("mark")
    jump house_search

label house_search_complete:
    scene bg victims_house_int with fade
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    
    narrator "You regroup in the hallway."
    $ show_character_speaking("mark")
    mark "That's everything. Framed photo, empty jewelry slot, and these playbills."
    $ show_character_speaking("nathan")
    nathan "Enough to start drawing lines."

    play sound phonering
    menu:
        "Pick up the call":
            stop sound
            phone "(over phone) Detective Torres Julia Mendez is here. Says she was Cadman's assistant."
            $ show_character_speaking("mark")
            mark "Tell her to wait. We're on our way."
            $ show_character_speaking("nathan")
            nathan "Showtime."
            
            hide mark at character_exit
            $ remove_character_tracking("mark")
            hide nathan at character_exit
            $ remove_character_tracking("nathan")
            stop music fadeout 2.0
            jump interrogation_julia_start

# ========================================
# INTERROGATION
# ========================================
label interrogation_julia_start:
    scene bg interrogation_room with fade
    play music "audio/bgm_interrogation.ogg" loop
    
    $ show_char_at_position("julia", "center")
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    
    narrator "Julia sits stiff, eyes darting."

    $ show_character_speaking("mark")
    mark "Julia Mendez, thank you for coming in. We appreciate your time."
    $ show_character_speaking("nathan")
    nathan "Before we begin, let's make one thing clear. We're here to understand, not accuse."
    $ show_character_speaking("julia")
    julia "I just want to help. Deborah meant a lot to me."
    $ show_character_speaking("mark")
    mark "Good. Let's start with some basics."

    $ pressure_points = 0

label interrogation_stage1:
    menu:
        "Apply Pressure":
            $ pressure_points += 1
            $ show_character_speaking("mark")
            mark "Perfect people don't end up dead without secrets."
            $ show_character_speaking("julia")
            julia "You think I killed her?!"
            jump interrogation_stage2
        "Show Empathy":
            $ show_character_speaking("mark")
            mark "No one deserves this. Help me."
            $ show_character_speaking("julia")
            julia "She said she felt watched."
            jump interrogation_stage2

label interrogation_stage2:
    menu:
        "Ask about photo" if "Framed Photo" in evidence_list:
            $ show_character_speaking("julia")
            julia "It was about the man running the theater. Scared her."
            $ evidence_list.remove("Framed Photo")
            jump interrogation_stage2

        "Ask about jewelry" if "Empty Jewelry Slot" in evidence_list:
            $ show_character_speaking("julia")
            julia "Locket. She wore it always. Now it's gone."
            $ evidence_list.remove("Empty Jewelry Slot")
            jump interrogation_stage2

        "Ask about playbills" if "Playbills" in evidence_list:
            $ show_character_speaking("julia")
            julia "She hated talking about The Marionette Hall."
            $ evidence_list.remove("Playbills")
            jump interrogation_stage2

        "End Interrogation":
            if pressure_points >= 2:
                jump end_interrogation_fail
            else:
                jump end_interrogation_success

label end_interrogation_fail:
    narrator "Julia shuts down. You leave with questions."
    hide julia at character_exit
    $ remove_character_tracking("julia")
    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    jump act2_phone_call

label end_interrogation_success:
    narrator "Julia whispers: Deborah met someone about 'old ghosts.'"
    hide julia at character_exit
    $ remove_character_tracking("julia")
    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    jump act2_phone_call

# ========================================
# OPERA HOUSE SCENE
# ========================================
label act2_phone_call:
    stop music fadeout 1.0
    play sound phonering
    menu:
        "Pick up the call":
            stop sound
            mark "(answers) Torres here."
            enrico "Another body. Adrian Vale — found dead at Scarpia Opera House."
            mark "Scarpia Opera House? The famous one?"
            enrico "Yeah. They had rehearsal scheduled this morning. He didn't answer calls, so his crew came here to wait for him. Instead, they found this."
            mark "Damn it. We're on our way."

    # --- OUTSIDE OPERA HOUSE ---
    scene bg opera_house with fade
    play music "audio/bgm_opera.ogg" loop
    narrator "Grand arches loom under the gray morning sky. Rain slicks the marble steps."

    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    $ show_char_at_position("enrico", "center")

    $ show_character_speaking("enrico")
    enrico "Glad you made it. This one's bad."
    $ show_character_speaking("mark")
    mark "Adrian Vale... the pianist?"
    $ show_character_speaking("enrico")
    enrico "Star of last season. They thought he'd just overslept. Guess not."
    $ show_character_speaking("nathan")
    nathan "So they walk in and—"
    $ show_character_speaking("enrico")
    enrico "—find him staged. Just like Cadman. Inside."

    hide enrico at character_exit
    $ remove_character_tracking("enrico")

    # --- CORRIDOR SCENE ---
    scene bg opera_corridor with fade
    narrator "The corridor stretches like an empty throat. Red carpets, gold accents — silence that feels alive."
    $ show_character_speaking("nathan")
    nathan "Creepy as hell. Ever been backstage before?"
    $ show_character_speaking("mark")
    mark "Yeah. Usually brighter. Full of life. This feels... dead."
    
    # --- OPERA STAGE SCENE ---
    scene bg opera_stage with fade
    narrator "Velvet curtains soaked in shadow. The stage smells of rosin and death."
    narrator "Adrian Vale sits at the piano. Fingers taped to ivory keys. Marionette threads glint in the dim light."

    $ forensic_done = False
    $ body_done = False

label opera_investigation_menu:
    if forensic_done and body_done:
        jump opera_investigation_complete

    menu:
        "Talk to Forensics" if not forensic_done:
            $ forensic_done = True
            $ show_char_at_position("wilson", "center")
            $ show_character_speaking("wilson")
            wilson "Same as before. Strangled, staged. But no note. No pocket watch this time."
            $ show_character_speaking("wilson")
            wilson "Further analysis after autopsy."
            hide wilson at character_exit
            $ remove_character_tracking("wilson")
            jump opera_investigation_menu

        "Examine the body" if not body_done:
            $ body_done = True
            narrator "His posture's rigid. Threads cut deep. This wasn't rushed — it's another performance."
            jump opera_investigation_menu

label opera_investigation_complete:
    narrator "The stage feels colder now. Two victims. One signature. One ghost pulling strings."
    
    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    stop music fadeout 2.0

    # --- BACK TO CHIEF'S OFFICE ---
    scene bg chief_office with fade
    play music "audio/bgm_police_office.ogg" loop
    
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    $ show_char_at_position("enrico", "center")
    
    $ show_character_speaking("enrico")
    enrico "Two murders. Two stages. One killer."
    $ show_character_speaking("mark")
    mark "He's escalating."
    $ show_character_speaking("nathan")
    nathan "And careful. No note, no watch this time."
    $ show_character_speaking("enrico")
    enrico "Which means he's adapting. Or playing with us."
    narrator "The case isn't just open — it's bleeding."
    
    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    hide enrico at character_exit
    $ remove_character_tracking("enrico")
    stop music fadeout 2.0
    jump act3_start

# ========================================
# ACT 3: THE GILDED CAGE
# ========================================
label act3_start:
    scene black
    show bg act3_image with fade
    $ renpy.pause(2.5)
    hide bg act3_image with fade

    scene bg policestation with fade
    play music "audio/bgm_police_office.ogg" loop
    
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")

    narrator "Tuesday, 9:15 AM — Veridia Police Department"
    $ show_character_speaking("mark")
    mark "Two staged murders, no leads, nothing that sticks."
    $ show_character_speaking("nathan")
    nathan "Theater theme. Threads. Pocket watch. And now silence."
    $ show_character_speaking("mark")
    mark "He's not slowing down. He's planning the next act."

    play sound phonering
    menu:
        "Pick up the call":
            stop sound
            phone "Detective Torres, this is dispatch. We have another one. Sepulcher Museum."
            $ show_character_speaking("mark")
            mark "Museum?"
            phone "Yes, sir. Staff found the curator dead when they opened this morning. Name's Malvoir Elegy."
            $ show_character_speaking("mark")
            mark "We're on our way."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")

    # --- MUSEUM CRIME SCENE ---
    scene bg museum_ext with fade
    narrator "Sepulcher Museum looms ahead — a monument of marble and silence."
    
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    
    $ show_character_speaking("nathan")
    nathan "Never liked museums. Too quiet. Too many ghosts."
    $ show_character_speaking("mark")
    mark "Today, one more ghost added."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")

    scene bg museum_int with fade
    play music "audio/bgm_museum.ogg" loop
    narrator "The curator, Malvoir Elegy, kneeled down on the floor — arms outstretched like a conductor."
    narrator "Threads glint like veins of silver in the pale light."
    scene bg forensic_museum with fade 
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")

    $ show_character_speaking("nathan")
    nathan "Same signature. The show goes on."
    $ show_character_speaking("mark")
    mark "Let's wrap this fast."

    $ show_char_at_position("wilson", "center")

    # --- FORENSIC SUMMARY ---
    $ show_character_speaking("wilson")
    wilson "No blood. No forced entry. Killer knew the layout."
    $ show_character_speaking("wilson")
    wilson "Found something odd, though. Hidden in his jacket — an old playbill. Marionette Hall."
    $ show_character_speaking("nathan")
    nathan "That again."
    $ show_character_speaking("mark")
    mark "The hall keeps coming back. And the victims — Cadman, Vale, Elegy — all connected to performance art."
    $ show_character_speaking("wilson")
    wilson "Coincidence?"
    $ show_character_speaking("mark")
    mark "Not a damn chance."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    hide wilson at character_exit
    $ remove_character_tracking("wilson")

    stop music fadeout 2.0
    jump enrico_truth

label enrico_truth:
    scene bg chief_office with fade
    play music "audio/bgm_police_office.ogg" loop
    
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    $ show_char_at_position("enrico", "center")
    
    $ show_character_speaking("enrico")
    enrico "Picture this. I'm standing. You're kneeling. What does that say?"
    $ show_character_speaking("mark")
    mark "...Power. Control."
    $ show_character_speaking("nathan")
    nathan "Dominance. He's proving he's above him."
    $ show_character_speaking("enrico")
    enrico "Exactly. Malvoir Elegy mattered to him. They knew each other."

    narrator "Enrico leans forward."
    $ show_character_speaking("enrico")
    enrico "Dig deep. History, grudges, old scars. This isn't random. Find the link."

    $ show_character_speaking("mark")
    mark "[player_name], did you notice something odd?"
    $ show_character_speaking("nathan")
    nathan "About the museum?"
    $ show_character_speaking("mark")
    mark "Not just that. We've seen a lot of old tickets to the Marionette Hall. And remember the framed picture of it in the bedroom?"
    $ show_character_speaking("nathan")
    nathan "Yeah, I remember. He was a pianist. Maybe he performed there years ago and kept it as a memory."
    $ show_character_speaking("mark")
    mark "Possible... but something's off. We never actually checked the hall itself, did we?"
    $ show_character_speaking("nathan")
    nathan "Now that you mention it... no. And I don't even think I've heard of it in use recently."
    $ show_character_speaking("mark")
    mark "Let's ask the Chief. He might know something."

    $ show_character_speaking("mark")
    mark "Chief, we found some references to a Marionette Hall. A bunch of tickets and a framed picture in the victim's room."
    $ show_character_speaking("nathan")
    nathan "Do you know anything about that place?"
    $ show_character_speaking("enrico")
    enrico "Marionette Hall... wow, that brings back memories. I used to go there as a teen. It was famous for puppet shows."
    $ show_character_speaking("enrico")
    enrico "The puppet master... he passed away. I think he was ill. After that, interest faded, and the hall shut down."
    $ show_character_speaking("enrico")
    enrico "Eventually, the building was demolished and replaced with the museum... the 'Sepulcher'."
    $ show_character_speaking("mark")
    mark "So... you're saying the man was killed in what used to be Marionette Hall?"
    $ show_character_speaking("enrico")
    enrico "Exactly. Strange coincidence."
    $ show_character_speaking("nathan")
    nathan "Did the puppet master have any relatives?"
    $ show_character_speaking("enrico")
    enrico "Not sure, but I'll have our records team look into it."
    $ show_character_speaking("enrico")
    enrico "In the meantime, go dig into the puppeteer's background. We need any lead we can get."
    $ show_character_speaking("mark")
    mark "I know someone. My dad's friend — Nolan. He used to be around during that era. Might know something."
    $ show_character_speaking("nathan")
    nathan "Let's go then."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    hide enrico at character_exit
    $ remove_character_tracking("enrico")

    stop music fadeout 2.0
    jump visit_nolan

label visit_nolan:
    scene bg street_day_rainy with fade
    play music "audio/bgm_nolan_visit.ogg" loop
    narrator "They arrive at Nolan's residence."
    
    scene bg nolan_house with dissolve
    play sound "sfx/door_knock.ogg"
    pause 1
    
    $ show_char_at_position("nolan", "center")
    $ show_character_speaking("nolan")
    nolan "Hey! Mark? Man, long time no see. Come in, come in!"
    
    hide nolan at character_exit
    $ remove_character_tracking("nolan")
    scene bg nolan_livingroom with dissolve
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    $ show_char_at_position("nolan", "center")

    $ show_character_speaking("nolan")
    nolan "Feels like ages. How've you been?"
    $ show_character_speaking("mark")
    mark "Good, good. We wanted to ask about something you might remember."
    $ show_character_speaking("mark")
    mark "You used to travel a lot, right?"
    $ show_character_speaking("nolan")
    nolan "Back in the day, yeah. Bit of a playboy, to be honest. Bars, theaters, girls, the whole thing."
    $ show_character_speaking("nathan")
    nathan "Do you remember a place called 'Marionette Hall'? Puppet shows and all that?"

    pause 0.5

    $ show_character_speaking("nolan")
    nolan "Hmm... Yeah, I remember now. That hall was something. Wait here."
    
    hide nolan at character_exit
    $ remove_character_tracking("nolan")
    scene black with fade
    pause 1
    scene bg nolan_livingroom with dissolve  
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    $ show_char_at_position("nolan", "center")

    $ show_character_speaking("nolan")
    nolan "Here — this dusty old photo. That's the puppeteer."

    # --- SHOW GEPPETO PHOTO WITH BLURRED BACKGROUND ---
    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    hide nolan at character_exit
    $ remove_character_tracking("nolan")
    scene bg nolan_livingroom_blurred
    show evidence_geppeto at truecenter
    with dissolve
    $ renpy.pause(3.0)
    hide evidence_geppeto
    scene bg nolan_livingroom with fade
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    $ show_char_at_position("nolan", "center")
    
    $ show_character_speaking("mark")
    mark "Can't make out the face... the photo's too old."
    $ show_character_speaking("nolan")
    nolan "His name was Geppeto. I'm pretty sure. He had a son too."
    $ show_character_speaking("nathan")
    nathan "He had a son? You're sure?"
    $ show_character_speaking("nolan")
    nolan "Positive. We used to be neighbors. That kid was always following his dad around. His name was... Arlecchino, I think."
    $ show_character_speaking("mark")
    mark "Arlecchino..."
    $ show_character_speaking("nolan")
    nolan "But after Geppeto died, I never saw the boy again."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    hide nolan at character_exit
    $ remove_character_tracking("nolan")

    jump back_to_station_with_info

label back_to_station_with_info:
    scene bg street_day_rainy with fade
    narrator "They call Enrico and return to the station."
    
    scene bg chief_office with dissolve
    play music "audio/bgm_police_office.ogg" loop
    $ show_char_at_position("enrico", "center")
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")

    $ show_character_speaking("mark")
    mark "Chief, the puppeteer's name was Geppeto. He had a son — Arlecchino."
    $ show_character_speaking("nathan")
    nathan "We got that from Nolan, a local who used to live near them. He confirmed the boy existed."
    $ show_character_speaking("enrico")
    enrico "Geppeto and Arlecchino... this is getting deeper than we thought."
    $ show_character_speaking("enrico")
    enrico "I'll have a full background check run immediately."
    $ show_character_speaking("nathan")
    nathan "Thanks, Chief. Let us know when you have something."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    hide enrico at character_exit
    $ remove_character_tracking("enrico")

    stop music fadeout 2.0
    jump act4_start

# ========================================
# ACT 4: THE DEAD MAN'S QUESTION (EXPANDED)
# ========================================
label act4_start:
    scene black
    show bg act4_image with fade
    $ renpy.pause(2.5)
    hide bg act4_image with fade
    $ renpy.pause(0.5)
    
    narrator "Wednesday, 8:02 AM — Veridia Police Department"

    scene bg chief_office with fade
    play music "audio/bgm_police_office.ogg" loop

    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    $ show_char_at_position("enrico", "center")

    $ show_character_speaking("enrico")
    enrico "We ran the Geppeto file. Turns out, he had a sister — Evelyn Keyes."
    $ show_character_speaking("enrico")
    enrico "She's still in Veridia. Not far from here."
    $ show_character_speaking("mark")
    mark "And you want us to talk to her?"
    $ show_character_speaking("enrico")
    enrico "I don't want you to talk to her, Torres — I want you to pull every splinter of truth from her. This woman's been sitting on decades of silence. Somewhere in it... is the boy."
    $ show_character_speaking("mark")
    mark "You think she knows where Arlecchino is?"
    $ show_character_speaking("enrico")
    enrico "If anyone does, it's her. And if she doesn't — she knows something that leads to him. Get moving."

    hide enrico at character_exit
    $ remove_character_tracking("enrico")

    # --- OUTSIDE POLICE STATION ---
    scene bg police_station_front with fade
    
    $ show_character_speaking("mark")
    mark "Do you really think Arlecchino's the killer? Or are we chasing another ghost in a city full of them?"
    $ show_character_speaking("nathan")
    nathan "The trail's too warm to be a ghost. Whether he's our man or just another pawn... we'll know soon enough."
    $ show_character_speaking("mark")
    mark "You sound confident."
    $ show_character_speaking("nathan")
    nathan "I'm not. That's why it bothers me."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")

    # --- EVELYN'S HOME EXTERIOR ---
    scene bg street_day_rainy with fade
    narrator "They arrive at a modest brick townhouse, rain pattering softly on the awning, each drop sounding like a clock tick marking down something inevitable."

    scene bg evelyn_house with dissolve
    play sound "sfx/door_knock.ogg"
    pause 1

    $ show_char_at_position("simon", "center")
    $ show_character_speaking("simon")
    simon "Yes? Who are you?"
    $ show_character_speaking("nathan")
    nathan "Detective [player_name], Veridia PD. This is Detective Torres. We'd like to speak with Mrs. Evelyn Keyes regarding an ongoing investigation."
    $ show_character_speaking("simon")
    simon "Come in, I'll get her."

    hide simon at character_exit
    $ remove_character_tracking("simon")
    scene bg evelyn_livingroom with dissolve
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    $ show_char_at_position("simon", "center")
    
    $ show_character_speaking("mark")
    mark "What's your name, kid?"
    $ show_character_speaking("simon")
    simon "Simon."
    narrator "Simon disappears down the hallway, his voice echoing as he calls for his mother."

    hide simon at character_exit
    $ remove_character_tracking("simon")
    $ show_char_at_position("evelyn", "center")
    
    $ show_character_speaking("evelyn")
    evelyn "Detectives... This is unusual. What's brought you here?"
    $ show_character_speaking("mark")
    mark "Mrs. Keyes, thank you for seeing us. We're looking into a series of staged killings. Your name came up in relation to your brother — Geppeto."
    $ show_character_speaking("evelyn")
    evelyn "Yes. The great puppeteer, as the papers once called him."
    $ show_character_speaking("nathan")
    nathan "How did he die?"
    $ show_character_speaking("evelyn")
    evelyn "On stage. Cardiac arrest, mid-performance. They say he never let go of the strings — fingers locked, even as his heart gave out."
    $ show_character_speaking("mark")
    mark "We're sorry for your loss."
    $ show_character_speaking("evelyn")
    evelyn "Don't be. Death was kinder than the life he lived. But... why bring this up after so many years?"

    $ show_character_speaking("nathan")
    nathan "Before we continue, do you happen to have a photograph of your brother, Geppeto? It could help our investigation."
    $ show_character_speaking("evelyn")
    evelyn "A photograph... It's been so long. I might have one in an old album. Please, wait here."

    hide evelyn at character_exit
    $ remove_character_tracking("evelyn")
    $ renpy.pause(2.0, hard=True)
    $ show_char_at_position("evelyn", "center")
    $ show_character_speaking("evelyn")
    evelyn "It took some finding. Here... this was taken not long before he passed."

    show evidence_real at truecenter with dissolve
    $ renpy.pause(3.0)
    hide evidence_real with dissolve

    $ show_character_speaking("nathan")
    nathan "This isn't about your brother's death. It's about your nephew — Arlecchino."
    $ show_character_speaking("evelyn")
    evelyn "Arlecchino? Why?"
    $ show_character_speaking("mark")
    mark "We believe he's connected to three murders — each victim posed like a memory frozen in time."
    $ show_character_speaking("evelyn")
    evelyn "...After Geppeto died, the boy came to me. He barely spoke. His eyes were like locked doors. My late husband hated having him here — he was a drunk... quick with his fists. First it was me. Then, when the boy didn't 'act normal,' it was him."
    $ show_character_speaking("nathan")
    nathan "So what happened?"
    $ show_character_speaking("evelyn")
    evelyn "I put him in Ashley Down Orphanage. It wasn't love — but it was safety. Or so I thought."
    $ show_character_speaking("mark")
    mark "You thought wrong?"
    $ show_character_speaking("evelyn")
    evelyn "I thought wrong. He ran away. No note. No goodbye. Just vanished one night. I filed a report. The police came, took it, and left. I never heard back."
    $ show_character_speaking("mark")
    mark "Do you still have that file?"
    $ show_character_speaking("evelyn")
    evelyn "Yes — but if you're really with the PD, you already have it. Don't you?"
    narrator "Her eyes linger on them, as though weighing their answers against some private truth she's never shared."

    $ show_character_speaking("mark")
    mark "Thank you for your cooperation, ma'am. Be careful."
    $ show_character_speaking("evelyn")
    evelyn "Detectives... if you find him — don't treat him like a man. He isn't one."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    hide evelyn at character_exit
    $ remove_character_tracking("evelyn")

    # --- RETURN TO STATION ---
    scene bg chief_office with fade
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    $ show_char_at_position("enrico", "center")
    
    $ show_character_speaking("mark")
    mark "Chief, we spoke with Evelyn Keyes. She confirmed Arlecchino was sent to an orphanage after his father's death."
    $ show_character_speaking("nathan")
    nathan "She also provided us with this photograph of her brother, Geppeto."

    show evidence_real at truecenter with dissolve
    $ renpy.pause(2.5)
    hide evidence_real with dissolve

    $ show_character_speaking("enrico")
    enrico "Background confirms it — Arlecchino stayed at Ashley Down for two years. Complaint was filed by Evelyn Keyes. The man in charge was Robert Berdella."
    $ show_character_speaking("nathan")
    nathan "What about him?"
    $ show_character_speaking("enrico")
    enrico "Expelled for beating a child. No charges filed. We have his address."
    $ show_character_speaking("mark")
    mark "We talking to him?"
    $ show_character_speaking("enrico")
    enrico "Yes. [player_name], go to Berdella's. Mark, check the orphanage."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    hide enrico at character_exit
    $ remove_character_tracking("enrico")

    jump split_investigation

# ========================================
# SPLIT INVESTIGATION
# ========================================
label split_investigation:
    # --- ORPHANAGE SCENE (MARK) ---
    scene bg orphanage_ext with fade
    play music "audio/bgm_investigation.ogg" loop
    narrator "Mark arrives at Ashley Down Orphanage."
    $ show_char_at_position("mark", "center")
    
    hide mark at character_exit
    $ remove_character_tracking("mark")
    scene bg orphanage_int with fade
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("james", "right")
    
    $ show_character_speaking("mark")
    mark "Good morning, sir. May I have your name?"
    $ show_character_speaking("james")
    james "Who are you in the first place?"
    $ show_character_speaking("mark")
    mark "Detective Mark Torres, here on an investigation."
    $ show_character_speaking("james")
    james "The name is James... James A. Johnston."
    $ show_character_speaking("mark")
    mark "I'm looking for any records of a boy using the name 'Arlecchino.'"
    $ show_character_speaking("james")
    james "We don't keep ghosts in our books, Detective. No such name here."
    $ show_character_speaking("mark")
    mark "Listen carefully. He's the son of the puppeteer, Geppeto."
    $ show_character_speaking("james")
    james "Wait... you said puppeteer , his name is Arlecchino?"
    $ show_character_speaking("mark")
    mark "you know something about him?"
    $ show_character_speaking("james")
    james "wait here sir"
    james "here sir have a look at this image"
    $ show_character_speaking("mark")
    mark "what is it ?"

    show evidence_arlecchino_drawing at truecenter with dissolve
    $ renpy.pause(3.0)
    hide evidence_arlecchino_drawing with dissolve

    $ show_character_speaking("james")
    james "after my joining here , which is after alrecchino ran off."
    james "when i was taking care of some kids one boy name richard was always been quite"
    $ show_character_speaking("mark")
    mark "Is something wrong with him"
    $ show_character_speaking("james")
    james "but later i found that alrecchino and richard were friends and without alrecchino richard feels sad"
    james "This drawing is done by richard, when i asked who it is he said it was alrecchino from his point of view"
    $ show_character_speaking("mark")
    mark "you know anything richard?"
    $ show_character_speaking("james")
    james "He was adopted after 6 months form alrecchino incident , recently in a car crash richard and his parents died"
    james "sir may i know why you are searching arlecchino"
    $ show_character_speaking("mark")
    mark "we suspect him for the 3 staged murders."
    $ show_character_speaking("james")
    james "If anything turns up, you'll be the first to know."
    narrator "Mark leaves, rain trailing him like an unshakable shadow."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide james at character_exit
    $ remove_character_tracking("james")
    stop music fadeout 2.0

    jump nathan_investigation

label nathan_investigation:
    # --- ROBERT BERDELLA'S HOME (NATHAN) ---
    scene bg robert_house_ext with fade
    play music "audio/bgm_tension.ogg" loop
    narrator "[player_name] stands before a quiet suburban home. Curtains drawn. No movement."
    $ show_char_at_position("nathan", "center")
    
    play sound "sfx/door_knock.ogg"
    pause 1
    $ show_character_speaking("nathan")
    nathan "Robert Berdella? Veridia PD — we need to talk."
    pause 1
    $ show_character_speaking("nathan")
    nathan "(muttering) Nothing..."
    play sound "sfx/door_knock.ogg"
    pause 1
    $ show_character_speaking("nathan")
    nathan "Still nothing."
    narrator "[player_name] tries the handle. Unlocked."

    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    scene bg robert_house_int with dissolve
    $ show_char_at_position("nathan", "center")
    
    narrator "The place is neat. Too neat. Every corner aligned. Every surface polished. It feels staged."
    $ show_character_speaking("nathan")
    nathan "(thinking) Where the hell are you, Berdella..."
    narrator "He checks the bedroom — and freezes."

    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    scene bg robert_bedroom with fade
    narrator "Robert Berdella lies sprawled across the bed. Eyes open. Skin pale. Gone."   
    
    $ show_char_at_position("nathan", "center")

    # CORRECTED WALL MESSAGE SEQUENCE
    narrator "[player_name]'s eyes scan the room, and then he sees it."
    narrator "On the wall, scrawled in jagged red paint, a message:"
    scene bg arlecchino_clue with fade
    $ renpy.pause(3.0)
    scene bg robert_bedroom
    $ show_char_at_position("nathan", "center")
    narrator "The words feel aimed at him… and at someone else beyond him."
    
    $ show_character_speaking("nathan")
    nathan "(grim) ...Damn."
    
    play sound "audio/phone_call.ogg"
    narrator "[player_name] calls Mark."
    $ show_character_speaking("nathan")
    nathan "Mark, get over here. Now. And bring forensics."
    narrator "He dials Enrico next."

    phone "[player_name]?"
    $ show_character_speaking("nathan")
    nathan "Chief, we have another body. Robert Berdella. And this time... there's a message."
    $ show_character_speaking("enrico")
    enrico "Another body?"
    $ show_character_speaking("nathan")
    nathan "Yeah. And this one knew something."
    narrator "The rain outside thickens, hammering the glass — as if the city itself is trying to drown the truth."

    hide nathan at character_exit
    $ remove_character_tracking("nathan")

    jump final_convergence

# ========================================
# FINAL CONVERGENCE AND CLIMAX
# ========================================
label final_convergence:
    scene bg robert_house_int with fade
    play music "audio/bgm_tension.ogg" loop
    
    narrator "Mark and forensics arrive. The house feels like a tomb."
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    $ show_char_at_position("wilson", "center")
    
    $ show_character_speaking("mark")
    mark "Jesus... what happened here?"
    $ show_character_speaking("nathan")
    nathan "Berdella's been dead for hours. Maybe days. But look at this."
    narrator "[player_name] points to the wall message."
    $ show_character_speaking("wilson")
    wilson "Same M.O. as the others. Staged. Theatrical. But this message... it's different."
    $ show_character_speaking("mark")
    mark "It's like he's talking to us directly."
    $ show_character_speaking("nathan")
    nathan "Or to someone watching us."

    narrator "Wilson examines the body."
    $ show_character_speaking("wilson")
    wilson "No threads this time. Just... positioned. Like he's sleeping."
    $ show_character_speaking("mark")
    mark "Why change the pattern?"
    $ show_character_speaking("nathan")
    nathan "Because Berdella wasn't a performance. He was a loose end."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    hide wilson at character_exit
    $ remove_character_tracking("wilson")

    scene bg chief_office with fade
    play music "audio/bgm_police_office.ogg" loop
    narrator "Back at the station, the pieces begin forming a picture."
    
    $ show_char_at_position("enrico", "center")
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    
    $ show_character_speaking("enrico")
    enrico "Four bodies. All connected to the Marionette Hall or Arlecchino's past."
    $ show_character_speaking("mark")
    mark "Cadman, Vale, Elegy... they were performances. But Berdella?"
    $ show_character_speaking("nathan")
    nathan "Berdella was personal. He hurt the boy."
    $ show_character_speaking("enrico")
    enrico "So we're dealing with someone methodical but emotional. Calculated revenge."
    $ show_character_speaking("mark")
    mark "The question is: is he done?"

    play sound phonering
    menu:
        "Answer the call":
            stop sound
            phone "Detective Torres? This is dispatch. We have a situation at the old Marionette Hall site."
            $ show_character_speaking("mark")
            mark "The museum? We were just there."
            phone "yes sir. Workers found something... someone."
            $ show_character_speaking("nathan")
            nathan "We're on our way."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    hide enrico at character_exit
    $ remove_character_tracking("enrico")

    jump final_showdown

# ========================================
# FINAL SHOWDOWN - REVISED
# ========================================
label final_showdown:
    scene black
    show bg final_image with fade
    $ renpy.pause(2.5)
    hide bg final_image with fade
    $ renpy.pause(0.5)
    
    scene black
    narrator "Evening has fallen. Construction lights cut through the darkness behind the museum."
    narrator "Police cars line the street, their red and blue lights painting the scene in urgent colors."

    scene bg crimescene_start with fade 
    play music "audio/bgm_final.ogg" loop
    
    narrator "A stage has appeared in the center of the museum."
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    
    $ show_character_speaking("mark")
    mark "How did a stage get here all of a sudden?"
    $ show_character_speaking("nathan")
    nathan "We have something else too..."
    nathan "Officers, open the curtains."

    # More cinematic transition
    hide mark with dissolve
    hide nathan with dissolve
    window hide dissolve
    $ renpy.pause(1.0)
    scene bg crimescene with fade
    narrator "The curtains opened, revealing Arlecchino's final performance."
    narrator "It's Arlecchino himself, standing and holding a puppet."
    
    # Reveal the final scene with all characters present
    scene bg crimescene_start with dissolve
    window show dissolve 
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    $ show_char_at_position("arlecchino", "center")
    
    narrator "As they approach, Arlecchino's eyes open. They're hollow, ancient, despite his young face."
    
    $ show_character_speaking("arlecchino")
    Arlecchino "You're not the only players in this game."
    $ show_character_speaking("nathan")
    nathan "Arlecchino?"
    $ show_character_speaking("arlecchino")
    Arlecchino "That name... died with my father. Along with everything else."
    $ show_character_speaking("mark")
    mark "Why? Why kill them?"
    
    $ show_character_speaking("arlecchino")
    Arlecchino "Why...? You really want to know? No, no... it’s not you asking, detective. It’s *them*. The ones holding the strings. The ones watching from the other side of the glass screen. They’re leaning in, waiting for me to justify myself like some villain in their little play."
    Arlecchino "But there’s no grand reason. No tragic sob story. I did it because I could. Because the silence before a scream is sweeter than any music... and because you wanted to hear it. Don’t lie to yourself. You came here for the blood, not the justice."
    Arlecchino "And you—yes, you, out there, pressing buttons, scrolling words—why are you still here? Don’t you feel it? The strings tightening around your wrists? Every choice you thought you made was mine. I *fed* you each scene, each whisper, each corpse, and you swallowed it with wide, shining eyes."
    
    $ show_character_speaking("nathan")
    nathan "You think this twisted act of yours is perfect?!"
    
    $ show_character_speaking("arlecchino")
    Arlecchino "Perfect? Hah! Perfection is sterile. Perfection is *dead*. No... my show is flawed, bleeding, screaming. That’s what makes it alive. That’s what makes it beautiful. You think you’re the critic, James? You think you can judge my art? No... the real critics are out there. Watching. Waiting. Their breath fogging the screen."
    Arlecchino "You laughed when you shouldn’t. You gasped when I wanted you to. You obeyed every cue, like good little marionettes. And now you’re disgusted? Afraid? No... you’re thrilled. And I can *feel* it. I can taste it."
    Arlecchino "So go on, detectives. Keep asking your empty questions. Because the only answer that matters is this—"  
    Arlecchino "*I am not the one on stage. You are.* And when the curtain falls, you’ll finally see whose strings have been pulling all along."
    Arlecchino "They watched. They all watched as he broke apart on this stage. As I broke apart after."
    
    $ show_character_speaking("mark")
    mark "Why did you kill them?"
    
    $ show_character_speaking("arlecchino")
    Arlecchino "Cadman was on the city council when they voted to demolish this place. Vale played here once and called it 'a circus for broken dreams.'"
    Arlecchino "Elegy... he bought the artifacts when they tore it down. Made a museum of our graves."
    
    $ show_character_speaking("nathan")
    nathan "And Berdella?"
    
    $ show_character_speaking("arlecchino")
    Arlecchino "(voice cracking) He taught me that pain was just another performance."
    
    narrator "The strings attached to him aren't props. They're self-inflicted. A final, twisted performance."
    
    $ show_character_speaking("arlecchino")
    Arlecchino "But you're not the only ones watching this, are you? Someone else is here. Someone who's been pulling strings longer than I have."
    
    narrator "His eyes look past them, toward something in the shadows they can't see."
    
    $ show_character_speaking("mark")
    mark "What do you mean?"
    
    $ show_character_speaking("arlecchino")
    Arlecchino "The real puppeteer never takes the stage. They just... watch. And pull. And laugh."
    
    narrator "His voice grows weaker."
    
    $ show_character_speaking("arlecchino")
    Arlecchino "I was never the one in control. None of us are."
    
    narrator "The strings go slack. The performance ends."
    
    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    hide arlecchino at character_exit
    $ remove_character_tracking("arlecchino")

    jump epilogue

# ========================================
# EPILOGUE
# ========================================
label epilogue:
    scene black with fade
    play music "audio/bgm_ending.ogg" loop
    
    narrator "Three months later..."
    
    scene bg chief_office with fade
    $ show_char_at_position("mark", "left")
    $ show_char_at_position("nathan", "right")
    $ show_char_at_position("enrico", "center")
    
    $ show_character_speaking("enrico")
    enrico "Case closed. Four murders solved. Perpetrator deceased."
    $ show_character_speaking("mark")
    mark "But those final words..."
    $ show_character_speaking("nathan")
    nathan "About someone else pulling the strings?"
    $ show_character_speaking("enrico")
    enrico "Delusions of a broken mind. Sometimes there's no deeper mystery, gentlemen."
    
    narrator "But as they file their final reports, none of them can shake the feeling..."
    narrator "That somewhere in the city, in the shadows between the streetlights..."
    narrator "Someone is watching."
    narrator "Someone is smiling."
    narrator "Someone is getting ready for the next performance."

    hide mark at character_exit
    $ remove_character_tracking("mark")
    hide nathan at character_exit
    $ remove_character_tracking("nathan")
    hide enrico at character_exit
    $ remove_character_tracking("enrico")

    scene black with fade
    narrator "THE END"
    narrator "Or is it?"
    
    # --- FINAL FOURTH WALL BREAK ---
    scene black
    narrator "Hey there, player."
    narrator "Enjoyed the show?"
    narrator "You thought you were just watching, didn't you?"
    narrator "But every click, every choice... those were your strings too."
    narrator "Sweet dreams."
    
    return

# ========================================
# PLACEHOLDER FOR FUTURE ACTS
# ========================================
label act5_start:
    # Placeholder for potential expansion
    narrator "To be continued..."
    return