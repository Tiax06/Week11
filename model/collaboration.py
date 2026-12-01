from model.author import Author

class Collaboration:
    a1 : Author #ORM (Object relational mapping): anzichè memorizzare l'id dell'autore memorizzo direttamente l'oggetto autore
    a2 : Author
    p : int


    def __str__(self):
        return f"{self.a1} - {self.a2} - {self.p}"