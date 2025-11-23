from author import Author
from magazine import Magazine
from article import Article

def main():
    # Create authors
    author1 = Author("Alice")
    author2 = Author("Bob")
    
    # Create magazines
    mag1 = Magazine("Tech Today", "Technology")
    mag2 = Magazine("Health Weekly", "Health")
    
    # Create articles
    art1 = Article(author1, mag1, "The Future of AI")
    art2 = Article(author2, mag2, "Healthy Living Tips")
    art3 = author1.add_article(mag2, "Benefits of Yoga")
    
    # Output author articles
    print(f"Articles written by {author1.name}: {[article.title for article in author1.articles()]}")
    print(f"Articles written by {author2.name}: {[article.title for article in author2.articles()]}")
    
    # Output magazines contributed to by author1
    print(f"Magazines {author1.name} has contributed to: {[mag.name for mag in author1.magazines()]}")
    
    # Output contributors to mag2
    print(f"Contributors to {mag2.name}: {[author.name for author in mag2.contributors()]}")
    
    # Output article titles for mag1
    print(f"Article titles in {mag1.name}: {mag1.article_titles()}")
    
    # Output top publisher magazine
    top_pub = Magazine.top_publisher()
    if top_pub:
        print(f"Top publisher is {top_pub.name} with {len(top_pub.articles())} articles")

if __name__ == "__main__":
    main()
