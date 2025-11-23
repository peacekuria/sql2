class Author:
    # Class variable to store all Article instances for association queries
    def __init__(self, name):
        # Validate name type and length
        if not isinstance(name, str):
            raise Exception("Author name must be a string")
        if len(name) == 0:
            raise Exception("Author name must be longer than 0 characters")
        self._name = name
        # Store articles written by this author
        self._articles = []
        
    @property
    def name(self):
        # Name is read-only property
        return self._name
    
    def articles(self):
        # Return a list of all articles written by the author
        return self._articles.copy()
    
    def magazines(self):
        # Return a unique list of magazines this author has contributed to
        magazines_set = set()
        for article in self._articles:
            magazines_set.add(article.magazine)
        return list(magazines_set)
    
    def add_article(self, magazine, title):
        # Create a new Article associated with this author and the magazine
        from article import Article
        article = Article(self, magazine, title)
        self._articles.append(article)
        magazine._articles.append(article)
        return article
    
    def topic_areas(self):
        # Returns unique list of magazine categories this author has contributed to
        if not self._articles:
            return None
        categories_set = set()
        for article in self._articles:
            categories_set.add(article.magazine.category)
        return list(categories_set)
