# CHARACTER DEFINITIONS
define guide = Character("Guide", color="#ffffff")

# Initialize default variables
default score = 0
default questions_answered = 0
default game_level = "beginner"
default game_state = "not_started"
default current_question = 0

# Save/Load system
init python:
    def save_game():
        persistent.game_state = game_state
        persistent.current_score = score
        persistent.questions_answered = questions_answered
        persistent.game_level = game_level
        persistent.game_saved = True
    
    def load_game():
        if hasattr(persistent, 'game_saved') and persistent.game_saved:
            store.score = getattr(persistent, 'current_score', 0)
            store.questions_answered = getattr(persistent, 'questions_answered', 0)
            store.game_level = getattr(persistent, 'game_level', "beginner")
            store.game_state = getattr(persistent, 'game_state', "not_started")

# The game starts here
label start:
    scene bg main
    show guide at center
    
    guide "Welcome to Cybersecurity Quiz Game!"
    guide "Test your knowledge and become a security expert."
    
    menu:
        "Start New Game":
            jump level_selection
        "Resume Game":
            jump resume_game
        "View Progress":
            jump view_progress
        "Quit":
            return

label level_selection:
    scene bg levels
    show guide at center
    
    guide "Select Your Difficulty Level:"
    
    menu:
        "Beginner Level":
            jump beginner_intro
        "Intermediate Level":
            jump intermediate_intro
        "Expert Level":
            jump expert_intro
        "Back to Main Menu":
            jump start

label view_progress:
    scene bg result
    show box4 at center
    
    guide "Your Cybersecurity Progress:"
    
    # Safe display of progress data
    $ current_level = persistent.cyber_level if hasattr(persistent, 'cyber_level') else "Not started"
    
    # Safe handling of cyber_score
    $ highest_score = 0
    if hasattr(persistent, 'cyber_score') and persistent.cyber_score is not None:
        $ highest_score = persistent.cyber_score
    
    $ last_level = persistent.game_level.upper() if hasattr(persistent, 'game_level') and persistent.game_level else "None"
    
    guide "Current Level: [current_level]"
    guide "Highest Score: [highest_score] points"
    guide "Last Level Played: [last_level]"
    guide "Complete all three levels to become a Cybersecurity Master!"
    
    menu:
        "Return to Level Selection":
            jump level_selection
        "Main Menu":
            jump start

label beginner_intro:
    scene bg learning
    show guide at center
    
    # Initialize game variables
    $ score = 0
    $ game_state = "in_progress"
    $ questions_answered = 0
    $ game_level = "beginner"
    
    guide "BEGINNER LEVEL: Basic Cybersecurity"
    guide "This level covers fundamental security concepts everyone should know."
    guide "Topics include:"
    guide "- Password security"
    guide "- Email safety"
    guide "- Basic threat recognition"
    guide "- Safe browsing habits"
    
    $ save_game()
    
    guide "Let's begin with 5 basic questions..."
    jump beginner_question1

label resume_game:
    # Initialize defaults first
    $ score = 0
    $ questions_answered = 0
    $ game_level = "beginner"
    $ game_state = "in_progress"
    
    # Then load saved data
    $ load_game()
    
    # Debug info
    python:
        debug_msg = "Resuming game: level=" + str(game_level) + ", questions_answered=" + str(questions_answered)
        print(debug_msg)
    
    if game_level == "beginner":
        if questions_answered == 0:
            jump beginner_question1
        elif questions_answered == 1:
            jump beginner_question2
        elif questions_answered == 2:
            jump beginner_question3
        elif questions_answered == 3:
            jump beginner_question4
        elif questions_answered == 4:
            jump beginner_question5
        else:
            jump beginner_results
            
    elif game_level == "intermediate":
        if questions_answered == 0:
            jump intermediate_question1
        elif questions_answered == 1:
            jump intermediate_question2
        else:
            jump intermediate_results
            
    elif game_level == "expert":
        if questions_answered == 0:
            jump expert_question1
        elif questions_answered == 1:
            jump expert_question2
        else:
            jump expert_results
    
    # Fallback
    guide "Unable to resume from previous save. Returning to level selection."
    jump level_selection

# BEGINNER LEVEL QUESTIONS
label beginner_question1:
    scene bg question
    show guide at left
    
    $ current_question = 1
    $ save_game()
    
    guide "Question 1: You get an email from your bank asking for your password. What do you do?"
    
    menu:
        "Send them my password - it's my bank!":
            $ score += 0
            guide "Never share passwords! Banks won't ask for them via email."
            $ questions_answered += 1
            $ save_game()
            jump beginner_question2
            
        "Ignore it and contact my bank directly":
            $ score += 2
            guide "Perfect! Always verify with the company directly."
            $ questions_answered += 1
            $ save_game()
            jump beginner_question2
            
        "Reply asking if it's really them":
            $ score += 1
            guide "Better to contact them directly through official channels."
            $ questions_answered += 1
            $ save_game()
            jump beginner_question2

label beginner_question2:
    scene bg question
    show guide at left
    $ current_question = 2
    $ save_game()
    
    guide "Question 2: A pop-up says you won a free iPhone. What's your move?"
    
    menu:
        "Click it immediately - free phone!":
            $ score += 0
            guide "Danger! This could install malware on your device."
            $ questions_answered += 1
            $ save_game()
            jump beginner_question3
            
        "Close it and keep browsing":
            $ score += 1
            guide "Safe choice, but running a scan is even better."
            $ questions_answered += 1
            $ save_game()
            jump beginner_question3
            
        "Close it and run a virus scan":
            $ score += 2
            guide "Excellent! Always be cautious with 'too good to be true' offers."
            $ questions_answered += 1
            $ save_game()
            jump beginner_question3

label beginner_question3:
    scene bg question
    show guide at left
    $ current_question = 3
    $ save_game()
    
    guide "Question 3: Time to create a new password. You choose:"
    
    menu:
        "password123 - easy to remember":
            $ score += 0
            guide "Too weak! Hackers can guess this easily."
            $ questions_answered += 1
            $ save_game()
            jump beginner_question4
            
        "MyCat'sName2024!":
            $ score += 1
            guide "Better, but personal info can be found on social media."
            $ questions_answered += 1
            $ save_game()
            jump beginner_question4
            
        "Blue-Sky-Mountain-42!":
            $ score += 2
            guide "Great! Long passphrases are secure and memorable."
            $ questions_answered += 1
            $ save_game()
            jump beginner_question4

label beginner_question4:
    scene bg question
    show guide at left
    $ current_question = 4
    $ save_game()
    
    guide "Question 4: You're using public WiFi. What should you do?"
    
    menu:
        "Browse normally - it's free!":
            $ score += 0
            guide "Risky! Your data could be intercepted on public networks."
            $ questions_answered += 1
            $ save_game()
            jump beginner_question5
            
        "Avoid logging into bank accounts":
            $ score += 1
            guide "Good precaution! Sensitive activities need extra protection."
            $ questions_answered += 1
            $ save_game()
            jump beginner_question5
            
        "Use a VPN for all browsing":
            $ score += 2
            guide "Excellent! VPNs encrypt your connection on public networks."
            $ questions_answered += 1
            $ save_game()
            jump beginner_question5

label beginner_question5:
    scene bg question
    show guide at left
    $ current_question = 5
    $ save_game()
    
    guide "Question 5: You receive a text with a link to track a package you didn't order. What do you do?"
    
    menu:
        "Click the link to see what it is":
            $ score += 0
            guide "Danger! This could be smishing - SMS phishing."
            $ questions_answered += 1
            $ save_game()
            jump beginner_results
            
        "Delete the message immediately":
            $ score += 1
            guide "Safe approach. Don't engage with suspicious messages."
            $ questions_answered += 1
            $ save_game()
            jump beginner_results
            
        "Delete it and block the number":
            $ score += 2
            guide "Perfect! You prevented future scam attempts."
            $ questions_answered += 1
            $ save_game()
            jump beginner_results

label beginner_results:
    scene bg result
    show guide at center
    
    $ final_score = score
    $ grade = "Beginner"
    
    if final_score >= 8:
        $ grade = "Security Savvy"
        guide "Excellent! You scored [final_score]/10 points!"
        guide "You have strong basic cybersecurity knowledge!"
    elif final_score >= 5:
        $ grade = "Learning Well"
        guide "Good job! You scored [final_score]/10 points."
        guide "You're on the right track with cybersecurity!"
    else:
        guide "You scored [final_score]/10 points."
        guide "Keep learning - cybersecurity is important!"
    
    # Safe handling of persistent data
    $ persistent.cyber_level = grade
    $ persistent.game_level = "beginner"
    
    # Safe score comparison - handle None values
    $ current_highest = 0
    if hasattr(persistent, 'cyber_score') and persistent.cyber_score is not None:
        $ current_highest = persistent.cyber_score
    
    if final_score > current_highest:
        $ persistent.cyber_score = final_score
    else:
        $ persistent.cyber_score = current_highest
    
    guide "Would you like to try the intermediate level next?"
    
    menu:
        "View Progress":
            jump view_progress
        "Try Intermediate Level":
            jump intermediate_intro
        "Level Selection":
            jump level_selection
        "Main Menu":
            jump start

# INTERMEDIATE LEVEL PLACEHOLDERS
label intermediate_intro:
    scene bg learning
    show guide at center
    
    $ score = 0
    $ game_state = "in_progress"
    $ questions_answered = 0
    $ game_level = "intermediate"
    
    guide "INTERMEDIATE LEVEL: Advanced Security Concepts"
    guide "Coming soon! This level will cover network security and advanced threats."
    
    guide "Returning to level selection..."
    jump level_selection

label intermediate_question1:
    jump intermediate_intro

label intermediate_question2:
    jump intermediate_intro

label intermediate_results:
    jump intermediate_intro

# EXPERT LEVEL PLACEHOLDERS
label expert_intro:
    scene bg learning
    show guide at center
    
    $ score = 0
    $ game_state = "in_progress"
    $ questions_answered = 0
    $ game_level = "expert"
    
    guide "EXPERT LEVEL: Cybersecurity Professional"
    guide "Coming soon! This level will cover enterprise security and incident response."
    
    guide "Returning to level selection..."
    jump level_selection

label expert_question1:
    jump expert_intro

label expert_question2:
    jump expert_intro

label expert_results:
    jump expert_intro

# END OF GAME
label end_game:
    scene bg main
    show guide at center
    
    guide "Thank you for playing Cybersecurity Quiz Game!"
    guide "You've completed all available content."
    guide "Check back later for more levels and questions!"
    
    menu:
        "View Progress":
            jump view_progress
        "Main Menu":
            jump start
        "Quit Game":
            return