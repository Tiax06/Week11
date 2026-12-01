from model.author import Author

class Collaboration:
    a1 : Author #ORM (Object relational mapping): anzichè memorizzare l'id dell'autore memorizzo direttamente l'oggetto autore
    a2 : Author
    p : int

    def __init__(self, a1, a2, p):
        self.a1 = a1
        self.a2 = a2
        self.p = p

    def __str__(self):
        return f"{self.a1} - {self.a2} - {self.p}"