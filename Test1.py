class Geography():
    def Book(self,Author,Title,Is_borrowed):
        self.Author = Author
        self.Title = Title
        self.Is_borrowed = Is_borrowed
class Reading():
    def Book(self,Author,Title,Is_borrowed):
        self.Author = Author
        self.Title = Title
        self.Is_borrowed = Is_borrowed
obj_Geo = Geography()
obj_Read = Reading()
for Books in (obj_Geo,obj_Read):
    Books.Author()
    Books.Title()
    Books.Is_borrowed()