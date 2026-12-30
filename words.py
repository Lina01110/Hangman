
import random 
import os

class EditWord():
    def __init__(self):
        self.update_dict=[]
        base_dir=os.path.dirname(os.path.abspath(__file__))
        path=os.path.join(base_dir,"words.txt")
        
        with open(path,"r",encoding="utf-8") as w:
            for word in w:
                word=word.strip().rstrip(" *")
                if word and len(word) > 5:
                    self.update_dict.append(word)        

    def edit_words(self):
        return random.choice(self.update_dict)



