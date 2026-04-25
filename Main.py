import random

class FakeCloutGame:
    def __init__(self, player_name):
        self.player_name = player_name
        self.level = 1
        self.balance = 1500
        self.position = 0  # 0 to 39 (40 spaces)
        self.clout_tokens = 0
        self.outfit = "Budget Hoodie"

    def roll_dice(self):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        steps = die1 + die2
        print(f"\n--- Rolling... {die1} and {die2} (Total: {steps}) ---")
        
        self.position = (self.position + steps) % 40
        
        if self.position < steps: # Passed GO
            self.pass_go()
            
        self.handle_space()

    def pass_go(self):
        # The Wealth Gap: Rewards grow as you level up
        reward = 200 * (1 + (self.level * 0.1))
        self.balance += reward
        print(f"Passed GO! Collected a stimulus check of ${reward:.2f}")

    def handle_space(self):
        # 70% Good (The Hustle) / 30% Poor (The System)
        chance = random.random()
        
        if chance < 0.70:
            self.trigger_hustle()
        else:
            self.trigger_system()

    def trigger_hustle(self):
        cards = [
            ("Tax Refund Loophole", 150),
            ("Side Hustle Viral", 100),
            ("Class Action Payout", 50),
            ("Found Grandma's Stash", 200)
        ]
        event, cash = random.choice(cards)
        self.balance += cash
        print(f"THE HUSTLE: {event}! +${cash}")

    def trigger_system(self):
        cards = [
            ("Gas Price Hike ($4/Gal)", 100),
            ("Insurance Premium Increase", 150),
            ("Shrinkflation Fee", 25),
            ("Automated Audit", 200)
        ]
        event, cost = random.choice(cards)
        self.balance -= cost
        print(f"THE SYSTEM: {event}! -${cost}")

    def check_status(self):
        # Leveling Logic
        if self.balance > 2500 and self.level == 1:
            self.level = 2
            self.outfit = "Business Casual Sweatpants"
            print("\n*** LEVEL UP! You are now Level 2. Outfit: Business Casual Sweatpants ***")
            
        print(f"\nSTATUS: {self.player_name} | Level: {self.level} | Balance: ${self.balance:.2f} | Outfit: {self.outfit}")

# --- GAME LOOP SIMULATION ---
my_game = FakeCloutGame("Future Billionaire")

for _ in range(5): # Simulate 5 turns
    my_game.roll_dice()
    my_game.check_status()
