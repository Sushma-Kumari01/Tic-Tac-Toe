class Game:
    def __init__(self):
        self.b = [' '] * 9
        self.p = 'X'

    def show(self):
        print("\n".join([
            f"{self.b[i]}|{self.b[i+1]}|{self.b[i+2]}" + ("\n-+-+-" if i < 6 else "")
            for i in range(0, 9, 3)
        ]), "\n")

    def play(self):
        while True:
            self.show()
            try:
                i = int(input(f"{self.p} turn (1-9): ")) - 1
                if self.b[i] != ' ': continue
            except:
                continue

            self.b[i] = self.p

            if any(self.b[a]==self.b[b]==self.b[c]!=' ' for a,b,c in
                   [(0,1,2),(3,4,5),(6,7,8),
                    (0,3,6),(1,4,7),(2,5,8),
                    (0,4,8),(2,4,6)]):
                self.show()
                print(self.p, "wins!")
                break

            if ' ' not in self.b:
                self.show()
                print("Draw!")
                break

            self.p = 'O' if self.p == 'X' else 'X'

Game().play()
