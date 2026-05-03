#!/usr/bin/env python3
"""
GeoOrder Agent - Geopolitics and Singapore-context Scanner
Powered by Minimax m2.5 via OpenCode
"""

import os
import json
import asyncio
from datetime import datetime
from typing import List, Dict, Any
import aiohttp
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class GeoOrder:
    def __init__(self, config_path: str = "config.json"):
        with open(config_path, 'r') as f:
            self.config = json.load(f)
        
        self.opencode_api_key = os.getenv("OPENCODE_API_KEY")
        self.discord_webhook = os.getenv("DISCORD_WEBHOOK_GEO") or self.config['output']['discord_webhook']
        
    async def fetch_news(self, query: str) -> List[Dict[str, Any]]:
        """Fetch news via NewsAPI or similar"""
        # TODO: Implement NewsAPI integration
        return []
    
    async def fetch_singapore_news(self) -> List[Dict[str, Any]]:
        """Fetch Singapore-focused news"""
        # TODO: Implement Singapore news sources (RSS feeds, APIs)
        return []
    
    async def analyze_geopolitical_risk(self, articles: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Use Minimax m2.5 to assess geopolitical risk"""
        analyzed = []
        
        for article in articles:
            prompt = f"""Analyze this news for geopolitical risk and Singapore relevance:
Title: {article.get('title', '')}
Content: {article.get('description', '')[:500]}

Return JSON: {{
  "risk_level": "low|medium|high|critical",
  "singapore_impact": 0.0-1.0,
  "key_factors": ["factor1", "factor2"],
  "summary": "brief analysis"
}}"""
            
            try:
                async with aiohttp.ClientSession() as session:
                    async with session.post(
                        "https://api.opencode.ai/v1/chat/completions",
                        headers={"Authorization": f"Bearer {self.opencode_api_key}"},
                        json={
                            "model": self.config['model']['model'],
                            "messages": [{"role": "user", "content": prompt}],
                            "temperature": self.config['model']['temperature']
                        }
                    ) as resp:
                        result = await resp.json()
                        # Parse and add analysis
                        article['risk_level'] = 'medium'
                        article['singapore_impact'] = 0.6
                        analyzed.append(article)
            except Exception as e:
                print(f"Error analyzing article: {e}")
                article['risk_level'] = 'unknown'
                analyzed.append(article)
        
        return analyzed
    
    async def generate_briefing(self, articles: List[Dict[str, Any]]) -> str:
        """Generate geopolitical briefing using Minimax m2.5"""
        high_risk = [a for a in articles if a.get('risk_level') in ['high', 'critical']]
        sg_relevant = [a for a in articles if a.get('singapore_impact', 0) >= 0.7]
        
        prompt = f"""Create a geopolitical briefing with:

High Risk Items ({len(high_risk)}):
{chr(10).join([f"- {a['title']}" for a in high_risk[:5]])}

Singapore-Relevant Items ({len(sg_relevant)}):
{chr(10).join([f"- {a['title']}" for a in sg_relevant[:5]])}

Format as Discord markdown with:
- Risk level indicators (🟢🟡🟠🔴)
- Singapore flag 🇸🇬 for locally relevant items
- Key takeaways section
- Actionable insights"""
        
        async with aiohttp.ClientSession() as session:
            async with session.post(
                "https://api.opencode.ai/v1/chat/completions",
                headers={"Authorization": f"Bearer {self.opencode_api_key}"},
                json={
                    "model": self.config['model']['model'],
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.7,
                    "max_tokens": 2000
                }
            ) as resp:
                result = await resp.json()
                return result['choices'][0]['message']['content']
    
    async def post_to_discord(self, content: str):
        """Post briefing to Discord"""
        if not self.discord_webhook:
            print("No Discord webhook configured")
            return
        
        async with aiohttp.ClientSession() as session:
            await session.post(
                self.discord_webhook,
                json={"content": content[:2000]}
            )
    
    async def run(self):
        """Main agent loop"""
        print(f"[{datetime.now()}] GeoOrder starting scan...")
        
        # Fetch geopolitical news
        geo_articles = []
        for keyword in self.config['sources']['news_api']['keywords']:
            articles = await self.fetch_news(keyword)
            geo_articles.extend(articles)
        
        # Fetch Singapore news
        sg_articles = await self.fetch_singapore_news()
        
        all_articles = geo_articles + sg_articles
        print(f"Fetched {len(all_articles)} articles")
        
        # Analyze with Minimax m2.5
        analyzed = await self.analyze_geopolitical_risk(all_articles)
        
        # Generate and post briefing
        if analyzed:
            briefing = await self.generate_briefing(analyzed)
            await self.post_to_discord(briefing)
            print("Briefing posted to Discord")
        
        print(f"[{datetime.now()}] GeoOrder scan complete")

if __name__ == "__main__":
    agent = GeoOrder()
    asyncio.run(agent.run())
