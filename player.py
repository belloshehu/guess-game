class Player:
    def __init__(self, last_name, first_name):
        self.last_name = last_name
        self.first_name = first_name
        self.score = 0

    def getInfo(self):
        return "Name: " + self.first_name + " " + self.first_name + ", score: " + str(self.score)

    def update_score(self, score):
        self.score = score
        return self.score

