#!/usr/bin/env python3
"""
Facebook Content Generator for Promethex Productions
Creates authentic, non-AI sounding posts for Facebook groups
"""

import random
from typing import List, Dict

class FacebookContentGenerator:
    def __init__(self):
        self.hooks = [
            "*ARTISTS AND SONGWRITERS*",
            "Nashville artists - listen up",
            "Your music deserves better",
            "Tired of expensive studios?",
            "Ready for that professional sound?",
            "Serious musicians only",
            "Stop settling for mediocre recordings"
        ]
        
        self.value_props = [
            "I wanna help YOU take your music to the next level",
            "I wanna give you that professional sound you've been looking for",
            "I wanna help you get that radio-ready sound you've been working toward",
            "I wanna help you get that major label sound without the major label budget"
        ]
        
        self.services = "recording, production, editing, mixing, or mastering"
        
        self.differentiators = [
            "state-of-the-art recording experience with affordable rates and fast turnaround times",
            "top-tier quality with rates you can actually afford and quick turnaround",
            "professional quality that won't break the bank with fast turnaround",
            "state-of-the-art recording experience with affordable rates and quick turnaround"
        ]
        
        self.contact = "promethexproductions@gmail.com or text (615)870-7461"
        
    def generate_post(self, focus: str = "balanced") -> str:
        """Generate a Facebook post with different focus areas"""
        
        hook = random.choice(self.hooks)
        value_prop = random.choice(self.value_props)
        differentiator = self.get_differentiator(focus)
        
        post = f"{hook} - {value_prop}. Promethex Productions offers {differentiator} for {self.services}. All genres of music welcome. Get in touch: {self.contact}"
        
        return post
    
    def get_differentiator(self, focus: str) -> str:
        """Get differentiator based on focus area"""
        if focus == "speed":
            return "state-of-the-art recording experience with fast turnaround times"
        elif focus == "affordable":
            return "professional quality with affordable rates"
        elif focus == "quality":
            return "state-of-the-art recording experience with professional results"
        else:
            return random.choice(self.differentiators)
    
    def generate_multiple_posts(self, count: int = 5) -> List[str]:
        """Generate multiple post variations"""
        posts = []
        focuses = ["balanced", "speed", "affordable", "quality"]
        
        for i in range(count):
            focus = focuses[i % len(focuses)]
            posts.append(self.generate_post(focus))
        
        return posts

if __name__ == "__main__":
    generator = FacebookContentGenerator()
    
    print("Generated Facebook Posts for Promethex Productions:")
    print("=" * 60)
    
    posts = generator.generate_multiple_posts(5)
    for i, post in enumerate(posts, 1):
        print(f"\nPost {i}:")
        print(post)
        print()
