# Name: Kasithat Panya
# Student ID: 6810545450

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
            if i.name == player_name:
                return False
        self.__players.append(Player(player_name, int(skill)))
        return True

    def remove_player(self, player_name):
        for i, p in enumerate(self.__players):
            if p.name == player_name:
                self.__players.pop(i)
                return True
        return False

    def get_report(self):
        count = len(self.__players)
        if count == 0:
            avg = 0.0
        else:
            total = sum(p.skill for p in self.__players)
            avg = total / count
        return "\n".join([
            "--- Team Report ---",
            f"Team: {self.team_name}",
            f"Players: {count}",
            f"Average Skill: {avg:.1f}",
        ])

league = {}

while True:
    cmd = input("Enter command: ").strip()
    if not cmd:
        print("Error: Invalid command.")
        continue

    parts = cmd.split()
    keyword = parts[0].lower()

    if keyword == "exit":
        print("Goodbye.")
        break

    elif keyword == "addteam":
        team_name = parts[1]
        if team_name in league:
            print(f"Error: Team {team_name} already exists.")
        else:
            league[team_name] = Team(team_name)
            print(f"Team {team_name} created.")

    elif keyword == "addplayer":
        team_name, player_name, skill = parts[1], parts[2], parts[3]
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

    elif keyword == "removeplayer":
        team_name, player_name = parts[1], parts[2]
        if team_name not in league:
            print("Error: Team not found.")
            continue
        if league[team_name].remove_player(player_name):
            print(f"Player {player_name} removed from {team_name}.")
        else:
            print(f"Error: Player {player_name} not found on team.")

    elif keyword == "report":
        team_name = parts[1]
        if team_name not in league:
            print("Error: Team not found.")
            continue
        print(league[team_name].get_report())

    else:
        print("Error: Invalid command.")
