# create a psl manager for a game
class PSLManager:
    def __init__(self):
        self.psl = {}
    def add_psl(self, name, psl):
        self.psl[name] = psl
    def get_psl(self, name):
        return self.psl.get(name, None)
# create a psl for a game
class PSL:
    def __init__(self, name):
        self.name = name
        self.rules = []
    def add_rule(self, rule):
        self.rules.append(rule)
    def get_rules(self):
        return self.rules
# create a rule for a game
class Rule:
    def __init__(self, name, description):
        self.name = name
        self.description = description
# create a game
class Game:
    def __init__(self, name):
        self.name = name
        self.psl = None
    def set_psl(self, psl):
        self.psl = psl
# create a game manager
class GameManager:
    def __init__(self):
        self.games = {}
    def add_game(self, game):
        self.games[game.name] = game
    def get_game(self, name):
        return self.games.get(name, None)
# create a psl manager
psl_manager = PSLManager()
# create a game manager
game_manager = GameManager()
# create a psl for a game
psl = PSL("Chess PSL")
psl.add_rule(Rule("Rule 1", "The game is played on an 8x8 board."))
psl.add_rule(Rule("Rule 2", "Each player has 16 pieces."))
# add the psl to the psl manager
psl_manager.add_psl(psl.name, psl)
# create a game
game = Game("Chess")
# set the psl for the game
game.set_psl(psl_manager.get_psl("Chess PSL"))
# add the game to the game manager
game_manager.add_game(game)
# get the game from the game manager
retrieved_game = game_manager.get_game("Chess")
# print the rules of the game
if retrieved_game and retrieved_game.psl:
    print(f"Rules for {retrieved_game.name}:")
    for rule in retrieved_game.psl.get_rules():
        print(f"{rule.name}: {rule.description}")
        # hello

