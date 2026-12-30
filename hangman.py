from ASCII import HANGMAN_PICS
from words import EditWord

class Hangman(EditWord):

    def __init__(self):
        super().__init__()  
        
    def play(self):
        self.secret=self.edit_words()
        self.higgen=["_"] * len(self.secret)
        self.errors=0
        self.max_errors=6
        self.lists=[]

        while self.errors < self.max_errors and "_" in self.higgen:
            print(HANGMAN_PICS[self.errors])
            print(" ".join(self.higgen))
            print(f"Список букв:{self.lists}")
            letter = input("Введите букву: ").lower()
            
            
            if letter in self.lists:
                print("Это буква уже была")
                continue
            self.lists.append(letter)
            
            if letter in self.secret:
                for i , ch in enumerate(self.secret):
                    if ch==letter:
                        self.higgen[i]=letter
                            
            else:
                self.errors += 1
                print(f"Oшибка! Осталось попыток: {self.max_errors-self.errors}")
                
        if "_" not in self.higgen:
            print("Ура, ты победил")
            
        else:
            print(f"Ты проиграл!Слово было : {self.secret}")
            print(HANGMAN_PICS[self.errors])
        
        
    def main(self): 
        prompt ="Начать новую игру или выйти из приложения?\n'Y'- да,'N'- нет\n"
        while True:   
            player=input(prompt )

            if player == "Y":
                self.play()
            elif player == "N":
                print("До новых встреч")
                break
            else:
                print("Ошибка,введите правильное значение!")


h=Hangman()
h.main()



