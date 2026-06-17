
import os
import sys
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title, step_text):
    print("\n" + "=" * 75)
    print(f" 🎓 ΚΕΦΑΛΑΙΟ: {title} ({step_text})")
    print("=" * 75 + "\n")

def run_double_exercise(title, explanation, example, correct_code):
    # ---- ΣΤΑΔΙΟ 1: ΜΕ ΠΑΡΑΔΕΙΓΜΑ ----
    while True:
        clear_screen()
        print_header(title, "Βήμα 1ο: Αντιγραφή & Εκμάθηση")
        print(f"📚 ΘΕΩΡΙΑ: {explanation}\n")
        print("--------------------------------------------------")
        print("💡 ΠΑΡΑΔΕΙΓΜΑ (Δες πώς γράφεται και αντίγραψέ το):")
        print(f"👉 {example}")
        print("--------------------------------------------------\n")
        
        user_input = input("⌨️  Γράψε τον κώδικα του παραδείγματος: ").strip()
        
        if user_input.replace(" ", "") == correct_code.replace(" ", ""):
            print("\n✅ Σωστά! Τώρα πάμε να δούμε αν το θυμάσαι...")
            time.sleep(1.5)
            break
        else:
            print(f"\n❌ Λάθος συντακτικό. Πρέπει να γράψεις ακριβώς: {correct_code}")
            time.sleep(2)

    # ---- ΣΤΑΔΙΟ 2: ΧΩΡΙΣ ΠΑΡΑΔΕΙΓΜΑ (ΜΕ ΜΗΧΑΝΙΣΜΟ 4 ΛΑΘΩΝ) ----
    wrong_attempts = 0
    while True:
        clear_screen()
        print_header(title, "Βήμα 2ο: Τέστ Μνήμης!")
        print(f"📚 ΘΕΩΡΙΑ: {explanation}\n")
        print("--------------------------------------------------")
        print("🔒 ΤΩΡΑ ΜΟΝΟΣ ΣΟΥ! (Το παράδειγμα κρύφτηκε)")
        print(f"⚠️  Λάθη: {wrong_attempts}/4")
        print("--------------------------------------------------\n")
        
        user_input = input("⌨️  Γράψε την εντολή από μνήμης: ").strip()
        
        if user_input.replace(" ", "") == correct_code.replace(" ", ""):
            print("\n🎉 ΜΠΡΑΒΟ! Το θυμήθηκες τέλεια! Πάτα Enter για το επόμενο...")
            input()
            break
        else:
            wrong_attempts += 1
            print(f"\n❌ Λάθος προσπάθεια!")
            time.sleep(1.5)
            
            # Αν συμπληρωθούν 4 αποτυχίες, ενεργοποιείται η βοήθεια
            if wrong_attempts >= 4:
                print("\n🔄 [ΒΟΗΘΕΙΑ] Έκανες 4 λάθη. Δες ξανά το παράδειγμα για 5 δευτερόλεπτα:")
                print("--------------------------------------------------")
                print(f"👉 {example}")
                print("--------------------------------------------------")
                time.sleep(5) # Του δίνει χρόνο να το δει
                
                # Τον αναγκάζει να το ξαναγράψει βλέποντάς το
                while True:
                    print("\n📝 Τώρα ξαναγράψε το σωστά για να προχωρήσεις:")
                    retry_input = input("⌨️  Κώδικας: ").strip()
                    if retry_input.replace(" ", "") == correct_code.replace(" ", ""):
                        print("\n✅ Πολύ ωραία, το εμπεδώσαμε! Πάτα Enter...")
                        input()
                        break
                    else:
                        print(f"❌ Πρέπει να το γράψεις ακριβώς έτσι: {correct_code}")
                break # Βγαίνει από το loop της άσκησης αφού το έγραψε σωστά

def main():
    clear_screen()
    print("=====================================================================")
    print("🤖 ΕΞΥΠΝΟ ΣΧΟΛΙΚΟ ΕΡΓΑΣΤΗΡΙΟ PYTHON: ΜΕ ΣΥΣΤΗΜΑ ΑΠΟΤΥΧΙΑΣ 4 ΛΑΘΩΝ 🤖")
    print("=====================================================================")
    print("Αν ένας μαθητής κάνει 4 λάθη στο τεστ μνήμης, το πρόγραμμα εμφανίζει")
    print("ξανά τη βοήθεια και τον βάζει να την πληκτρολογήσει για να μάθει!")
    print("=====================================================================")
    input("\nΠάτα Enter για να ξεκινήσει το μάθημα στην τάξη...")

    # 1. Εισαγωγή βιβλιοθήκης
    run_double_exercise(
        "Import Pygame",
        "Φέρνουμε τη βιβλιοθήκη pygame στο πρόγραμμα για να μπορούμε να έχουμε γραφικά.",
        "import pygame",
        "import pygame"
    )

    # 2. Αρχικοποίηση
    run_double_exercise(
        "Αρχικοποίηση (Init)",
        "Ξεκινάμε τις μηχανές και τα συστήματα ήχου/γραφικών της pygame.",
        "pygame.init()",
        "pygame.init()"
    )

    # 3. Μεταβλητή Σκορ
    run_double_exercise(
        "Μεταβλητές (Score)",
        "Δημιουργούμε μια μεταβλητή για να αποθηκεύουμε το σκορ του παίκτη.",
        "score = 0",
        "score = 0"
    )

    # 4. Μεταβλητή Ζωών
    run_double_exercise(
        "Μεταβλητές (Lives)",
        "Δημιουργούμε μια μεταβλητή για τις ζωές του παίκτη.",
        "lives = 3",
        "lives = 3"
    )

    # 5. Παράθυρο
    run_double_exercise(
        "Δημιουργία Παραθύρου",
        "Ανοίγουμε μια οθόνη με διαστάσεις 800x600 pixels (προσοχή στις διπλές παρενθέσεις).",
        "win = pygame.display.set_mode((800, 600))",
        "win = pygame.display.set_mode((800, 600))"
    )

    # 6. Ρολόι (FPS)
    run_double_exercise(
        "Έλεγχος Ταχύτητας (Clock)",
        "Φτιάχνουμε ένα ρολόι για να κλειδώσουμε την ταχύτητα του παιχνιδιού στα 60 FPS.",
        "clock = pygame.time.Clock()",
        "clock = pygame.time.Clock()"
    )

    # 7. Game Loop
    run_double_exercise(
        "Ο Βρόχος του Παιχνιδιού (While Loop)",
        "Το loop που τρέχει για πάντα όσο το running είναι True, ώστε να μην κλείνει το παιχνίδι.",
        "while running:",
        "while running:"
    )

    # 8. Ρύθμιση FPS
    run_double_exercise(
        "Ρύθμιση Καρέ (Tick)",
        "Λέμε στο ρολόι να τρέχει το παιχνίδι ακριβώς 60 φορές το δευτερόλεπτο.",
        "clock.tick(60)",
        "clock.tick(60)"
    )

    # 9. Έλεγχος Πληκτρολογίου
    run_double_exercise(
        "Διάβασμα Πλήκτρων (Get Pressed)",
        "Ρωτάμε την pygame ποια κουμπιά είναι πατημένα αυτή τη στιγμή στο πληκτρολόγιο.",
        "keys = pygame.key.get_pressed()",
        "keys = pygame.key.get_pressed()"
    )

    # 10. Έλεγχος Ζωών (If)
    run_double_exercise(
        "Έλεγχος Ήττας (If)",
        "Αν οι ζωές γίνουν 0, το παιχνίδι πρέπει να σταματήσει (μην ξεχνάς το : στο τέλος).",
        "if lives == 0:",
        "if lives == 0:"
    )

    # 11. Καθαρισμός Οθόνης
    run_double_exercise(
        "Γέμισμα Οθόνης (Fill)",
        "Βάφουμε την οθόνη 'win' με μαύρο χρώμα (0,0,0) για να σβήσουν τα παλιά γραφικά.",
        "win.fill((0, 0, 0))",
        "win.fill((0, 0, 0))"
    )

    # 12. Ανανέωση Γραφικών
    run_double_exercise(
        "Ανανέωση Οθόνης (Flip)",
        "Σπρώχνουμε όλα τα νέα γραφικά από τη μνήμη στην οθόνη για να τα δει ο παίκτης.",
        "pygame.display.flip()",
        "pygame.display.flip()"
    )

    # ---- ΣΥΝΘΕΣΗ ΚΑΙ ΕΜΦΑΝΙΣΗ ΠΑΙΧΝΙΔΙΟΥ ----
    clear_screen()
    print("=====================================================================")
    print("🎉 ΜΠΡΑΒΟ! ΟΛΑ ΤΑ ΜΑΘΗΜΑΤΑ ΟΛΟΚΛΗΡΩΘΗΚΑΝ ΜΕ ΕΠΙΤΥΧΙΑ! 🎉")
    print("=====================================================================")
    print("Όλες οι εντολές που γράψατε μόλις ενώθηκαν για να φτιάξουν το παιχνίδι.")
    input("\nΠάτα Enter για να αποκαλυφθεί ο πλήρης κώδικας του παιχνιδιού...")
    
    clear_screen()
    print("=====================================================================")
    print("🚀 ΑΝΤΙΓΡΑΨΤΕ ΤΟΝ ΚΩΔΙΚΑ ΣΕ ΕΝΑ ΑΡΧΕΙΟ 'game.py' ΓΙΑ ΝΑ ΠΑΙΞΕΤΕ!")
    print("=====================================================================\n")

    game_code = """import pygame
import random
import sys

# [ΜΑΘΗΜΑ 1 & 2]
import pygame
pygame.init()

# [ΜΑΘΗΜΑ 5]
WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Game με Δίχτυ Ασφαλείας!")

# [ΜΑΘΗΜΑ 6]
clock = pygame.time.Clock()

# [ΜΑΘΗΜΑ 3 & 4]
score = 0
lives = 3
running = True

p_x, p_y = WIDTH // 2, HEIGHT - 70
e_x, e_y = random.randint(0, WIDTH - 40), -40

# [ΜΑΘΗΜΑ 7]
while running:
    
    # [ΜΑΘΗΜΑ 8]
    clock.tick(60)
    
    # [ΜΑΘΗΜΑ 11]
    win.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # [ΜΑΘΗΜΑ 9]
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and p_x > 0: 
        p_x -= 8
    if keys[pygame.K_RIGHT] and p_x < WIDTH - 50: 
        p_x += 8

    e_y += 6
    if e_y > HEIGHT:
        e_x = random.randint(0, WIDTH - 40)
        e_y = -40
        score += 1

    if (p_x < e_x + 40 and p_x + 50 > e_x and p_y < e_y + 40 and p_y + 50 > e_y):
        lives -= 1
        e_x = random.randint(0, WIDTH - 40)
        e_y = -40
        
        # [ΜΑΘΗΜΑ 10]
        if lives == 0:
            print(f"💥 GAME OVER! Σκορ: {score}")
            running = False

    pygame.draw.rect(win, (0, 255, 0), (p_x, p_y, 50, 50)) 
    pygame.draw.rect(win, (255, 0, 0), (e_x, e_y, 40, 40)) 

    # [ΜΑΘΗΜΑ 12]
    pygame.display.flip() 

pygame.quit()
sys.exit()"""

    print(game_code)
    print("\n=====================================================================")

if __name__ == "__main__":
    main()
