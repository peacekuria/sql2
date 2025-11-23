class Magazine:
    # Class variable to track all magazines for class-level queries
    _all_magazines = []
    
    def __init__(self, name, category):
        # Validate name type and length
        if not isinstance(name, str):
            raise Exception("Magazine name must be a string")
        if not (2 <= len(name) <= 16):
            raise Exception("Magazine name must be between 2 and 16 characters")
        # Validate category type and length
        if not isinstance(category, str):
            raise Exception("Magazine category must be a string")
        if len(category) == 0:
            raise Exception("Magazine category must be longer than 0 characters")
        
        self._name = name
        self._category = category
        self._articles = []
        
        # Add this magazine to the class variable list
        Magazine._all_magazines.append(self)
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        # Allow changing name with validations
        if not isinstance(value, str):
            raise Exception("Magazine name must be a string")
        if not (2 <= len(value) <= 16):
            raise Exception("Magazine name must be between 2 and 16 characters")
        self._name = value
    
    @property
    def category(self):
        return self._category
    
    @category.setter
    def category(self, value):
        # Allow changing category with validations
        if not isinstance(value, str):
            raise Exception("Magazine category must be a string")
        if len(value) == 0:
            raise Exception("Magazine category must be longer than 0 characters")
        self._category = value
    
    def articles(self):
        # Return a list of all articles published by this magazine
        return self._articles.copy()
    
    def contributors(self):
        # Return a unique list of authors who have written for this magazine
        contributors_set = set()
        for article in self._articles:
            contributors_set.add(article.author)
        return list(contributors_set)
    
    def article_titles(self):
        # Return a list of all article titles written for this magazine
        if not self._articles:
            return None
        titles = [article.title for article in self._articles]
        return titles
    
    def contributing_authors(self):
        # Return authors who have written more than 2 articles for this magazine
        if not self._articles:
            return None
        author_article_count = {}
        for article in self._articles:
            author = article.author
            author_article_count[author] = author_article_count.get(author, 0) + 1
        authors_more_than_two = [author for author, count in author_article_count.items() if count > 2]
        if authors_more_than_two:
            return authors_more_than_two
        else:
            return None
    
    @classmethod
    def top_publisher(cls):
        # Returns the Magazine instance with the most articles
        if not cls._all_magazines:
            return None
        max_articles = -1
        top_magazine = None
        for mag in cls._all_magazines:
            count = len(mag._articles)
            if count > max_articles:
                max_articles = count
                top_magazine = mag
        return top_magazine
