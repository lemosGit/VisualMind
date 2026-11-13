
# crie uma classe book com
# title
# author
# pages
# metodos is_long que retorna True quando estiver pelo menos 300 paaginas

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def is_long(self):
        return (self.pages >= 300)

book = Book("escrever", "lemos", 301)

if  book.is_long():
    print("Numero de pagina maior que 100")
else:
    pass


