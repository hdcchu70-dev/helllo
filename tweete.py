#!/usr/bin/env python3
"""
Tweete - A simple Twitter-like application
"""

class Tweete:
    def __init__(self, author, content, timestamp=None):
        self.author = author
        self.content = content
        self.timestamp = timestamp or self._get_current_timestamp()
        self.likes = 0
        self.retweets = 0
    
    def _get_current_timestamp(self):
        from datetime import datetime
        return datetime.now()
    
    def like(self):
        """Add a like to the tweete"""
        self.likes += 1
    
    def retweet(self):
        """Retweet this tweete"""
        self.retweets += 1
    
    def __str__(self):
        return f"@{self.author}: {self.content}\n[Likes: {self.likes}, Retweets: {self.retweets}]"


class TweeteManager:
    def __init__(self):
        self.tweetes = []
    
    def post_tweete(self, author, content):
        """Post a new tweete"""
        tweete = Tweete(author, content)
        self.tweetes.append(tweete)
        return tweete
    
    def get_all_tweetes(self):
        """Get all tweetes"""
        return self.tweetes
    
    def get_tweetes_by_author(self, author):
        """Get all tweetes by a specific author"""
        return [t for t in self.tweetes if t.author == author]


if __name__ == "__main__":
    # Example usage
    manager = TweeteManager()
    
    # Post some tweetes
    t1 = manager.post_tweete("alice", "Hello World!")
    t2 = manager.post_tweete("bob", "Python is awesome!")
    t3 = manager.post_tweete("alice", "Working on a new project")
    
    # Like and retweet
    t1.like()
    t1.like()
    t1.retweet()
    
    t2.like()
    
    # Display all tweetes
    print("All Tweetes:")
    print("-" * 50)
    for tweete in manager.get_all_tweetes():
        print(tweete)
        print()
