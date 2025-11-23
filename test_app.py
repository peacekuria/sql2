import unittest
from author import Author
from magazine import Magazine
from article import Article

class TestAuthorMagazineArticle(unittest.TestCase):

    def setUp(self):
        self.author1 = Author("Alice")
        self.author2 = Author("Bob")
        self.mag1 = Magazine("Tech Today", "Technology")
        self.mag2 = Magazine("Health Weekly", "Health")
        self.article1 = Article(self.author1, self.mag1, "The Future of AI")
        self.article2 = Article(self.author2, self.mag2, "Healthy Living Tips")
        self.article3 = self.author1.add_article(self.mag2, "Benefits of Yoga")

    def test_author_creation(self):
        self.assertEqual(self.author1.name, "Alice")
        self.assertEqual(self.author2.name, "Bob")

    def test_magazine_creation(self):
        self.assertEqual(self.mag1.name, "Tech Today")
        self.assertEqual(self.mag1.category, "Technology")
        self.assertEqual(self.mag2.name, "Health Weekly")
        self.assertEqual(self.mag2.category, "Health")

    def test_article_creation(self):
        self.assertEqual(self.article1.title, "The Future of AI")
        self.assertEqual(self.article1.author, self.author1)
        self.assertEqual(self.article1.magazine, self.mag1)

    def test_author_articles(self):
        articles_titles = [article.title for article in self.author1.articles()]
        self.assertIn("The Future of AI", articles_titles)
        self.assertIn("Benefits of Yoga", articles_titles)

    def test_magazine_contributors(self):
        contributors = [author.name for author in self.mag2.contributors()]
        self.assertIn("Alice", contributors)
        self.assertIn("Bob", contributors)

    def test_magazine_article_titles(self):
        self.assertIn("The Future of AI", self.mag1.article_titles())
        self.assertIn("Benefits of Yoga", self.mag2.article_titles())

    def test_top_publisher(self):
        top_publisher = Magazine.top_publisher()
        self.assertEqual(top_publisher.name, "Health Weekly")

if __name__ == "__main__":
    unittest.main()
