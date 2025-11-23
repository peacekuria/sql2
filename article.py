class Article:
    def __init__(self, author, magazine, title):
        # Validate author type
        if not isinstance(author, object) or not hasattr(author, "name"):
            raise Exception("author must be an Author instance")
        # Validate magazine type
        if not isinstance(magazine, object) or not hasattr(magazine, "name") or not hasattr(magazine, "category"):
            raise Exception("magazine must be a Magazine instance")
        # Validate title type and length
        if not isinstance(title, str):
            raise Exception("title must be a string")
        if not (5 <= len(title) <= 50):
            raise Exception("title must be between 5 and 50 characters")
        
        self._author = author
        self._magazine = magazine
        self._title = title
        # Append this article to author's and magazine's articles list
        if not hasattr(author, "_articles"):
            author._articles = []
        if not hasattr(magazine, "_articles"):
            magazine._articles = []
        author._articles.append(self)
        magazine._articles.append(self)
    
    @property
    def author(self):
        # Author is readable and writable
        return self._author
    
    @author.setter
    def author(self, value):
        # Validate new author type
        if not isinstance(value, object) or not hasattr(value, "name"):
            raise Exception("author must be an Author instance")
        # Remove self from old author's articles list
        if self._author and hasattr(self._author, "_articles") and self in self._author._articles:
            self._author._articles.remove(self)
        # Add self to new author's articles list
        if not hasattr(value, "_articles"):
            value._articles = []
        value._articles.append(self)
        self._author = value
    
    @property
    def magazine(self):
        # Magazine is readable and writable
        return self._magazine
    
    @magazine.setter
    def magazine(self, value):
        # Validate new magazine type
        if not isinstance(value, object) or not hasattr(value, "name") or not hasattr(value, "category"):
            raise Exception("magazine must be a Magazine instance")
        # Remove self from old magazine's articles list
        if self._magazine and hasattr(self._magazine, "_articles") and self in self._magazine._articles:
            self._magazine._articles.remove(self)
        # Add self to new magazine's articles list
        if not hasattr(value, "_articles"):
            value._articles = []
        value._articles.append(self)
        self._magazine = value
    
    @property
    def title(self):
        # Title is read-only after instantiation
        return self._title
