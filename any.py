

class Player:
    def __init__(self, name, skill):
        self.name = name 
        self.skill = int(skill)

class Team:
    def __init__(self, team_name):
        self.team_name = team_name
        self.__players = []

    def add_player(self, player_name, skill):
        for i in self.__players:
            if i == player_name:
                return False
        self.__players.append(Player(player_name, int(skill)))
        return True
    
    def remove_player(self, player_name):
        for i in self.__players:
            if i == player_name:
                self.__players.pop(i)
                return True
        return False
    
    def get_report(self):
        count = len(self.__players)
        if count == 0:
            avg = 0.0
        else:
            total = sum(i.skill for i in self.__players)
            avg = total / count  
        

        return "\n".join([
            "--- Team Report ---",
            f"Team: {self.team_name}",
            f"Players: {len(self.__players)}"
            f"Average Skill: {avg:.1f}"
        ])
    
league = {}

while True:
    com = input("Enter command: ").split()
    com1 = com[0].lower()
    if not com:
        print("Error: Invalid command.")
    if com1 == "exit":
        print("Goodbye!.")

        
    elif com1 == "addteam":
        if com[1] in league:
            print(f"Error: Team {com[1]} already exists.")
        else:
            league[com[1]] = Team(com[1])
            print(f"Team {com[1]} created.")

    elif com1 == "addplayer":
        team_name, player_name, skill = com[1], com[2], com[3]
        if team_name not in league:
            print("Error: Team not found.")
            continue
        try:
            val = int(skill)
        except ValueError:
            print("Error: Skill must be an integer.")
            continue
        if league[team_name].add_player(player_name, val):
            print(f"Player {player_name} added to {team_name}.")
        else:
            print(f"Error: Player {player_name} already on team.")


    elif com1 == "removeplayer":
        team_name, player_name = com[1], com[2]
        if team_name not in league:
            print("Error: Team not found.")
            continue
        
        if  league[team_name].remove_player(player_name):
            print(f"Player {player_name} removed from {team_name}.")
        else:
            print(f"Error: Player {player_name} not found on team.")
    
    elif com1 == "report":
        team_name = com[1]
        if team_name not in league:
            print("Error: Team not found.")
            continue
        else:
             print(league[team_name].get_report())

