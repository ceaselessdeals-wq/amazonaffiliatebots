import requests
import tweepy
import schedule
import time
import random
import re
import json
import os
from datetime import datetime
from bs4 import BeautifulSoup
from dotenv import load_dotenv

# Įkelti kintamuosius iš .env failo
load_dotenv()

class AmazonAffiliateBot:
    def __init__(self):
        # 🔥 TAVO DUOMENYS 🔥
        self.affiliate_tag = "eurotechfinde-20"  # Tavo Amazon affiliate tag
        self.twitter_username = "@CeaselessDeals"  # Tavo Twitter username
        
        # Twitter API Keys (įrašyti iš .env failo)
        self.twitter_api_key = os.getenv('TWITTER_API_KEY')
        self.twitter_api_secret = os.getenv('TWITTER_API_SECRET')
        self.twitter_access_token = os.getenv('TWITTER_ACCESS_TOKEN')
        self.twitter_access_secret = os.getenv('TWITTER_ACCESS_SECRET')
        
        # Tikrinti ar visi key'ai užpildyti
        self.validate_credentials()
        
        # Twitter client
        self.client = tweepy.Client(
            consumer_key=self.twitter_api_key,
            consumer_secret=self.twitter_api_secret,
            access_token=self.twitter_access_token,
            access_token_secret=self.twitter_access_secret
        )
        
        print(f"✅ {self.twitter_username} Amazon Affiliate Bot inicijuotas!")
        print(f"🎯 Affiliate Tag: {self.affiliate_tag}")
    
    def validate_credentials(self):
        """Tikrina ar visi reikalingi key'ai užpildyti"""
        required = {
            'TWITTER_API_KEY': self.twitter_api_key,
            'TWITTER_API_SECRET': self.twitter_api_secret,
            'TWITTER_ACCESS_TOKEN': self.twitter_access_token,
            'TWITTER_ACCESS_SECRET': self.twitter_access_secret
        }
        
        missing = [key for key, value in required.items() if not value]
        if missing:
            print("❌ TRŪKSTA TWITTER API KEY'AŲ:")
            for key in missing:
                print(f"   - {key}")
            print("\n🔧 Patikrink .env failą!")
            exit(1)
    
    def get_amazon_deals(self):
        """Tavo produktai su trumpais affiliate links"""
        print("🔄 Loading your custom UK Amazon deals...")
        
        your_products = [
            {
                'title': "Oral-B Electric Toothbrush with Gentle Cleaning",
                'price': "£34.99 (-65%)",
                'url': f"https://www.amazon.co.uk/dp/B0DNFZ4PPQ/?tag={self.affiliate_tag}",
                'category': 'health'
            },
            {
                'title': "Samsung 23L Microwave Oven MS23K3513AK",
                'price': "£75.00 (-46%)", 
                'url': f"https://www.amazon.co.uk/dp/B0798HL5NF/?tag={self.affiliate_tag}",
                'category': 'kitchen'
            },
            {
                'title': "Logitech G923 Racing Wheel with Force Feedback",
                'price': "£208.99 (-40%)",
                'url': f"https://www.amazon.co.uk/dp/B0FKN5F96V/?tag={self.affiliate_tag}",
                'category': 'gaming'
            },
            {
                'title': "Shark Performance High Velocity Vacuum Cleaner",
                'price': "£125.99 (-30%)",
                'url': f"https://www.amazon.co.uk/dp/B0DD4HX69Z/?tag={self.affiliate_tag}", 
                'category': 'home'
            },
            {
                'title': "MSI 27-inch Curved Gaming Monitor 274CXF",
                'price': "£98.98 (-41%)",
                'url': f"https://www.amazon.co.uk/dp/B0DQD9K83L/?tag={self.affiliate_tag}",
                'category': 'electronics'
            },
            {
                'title': "eufy Robot Vacuum with Auto-Emptying Station",
                'price': "£529.00 (-34%)", 
                'url': f"https://www.amazon.co.uk/dp/B0DJR4YZ14/?tag={self.affiliate_tag}",
                'category': 'home'
            },
            {
                'title': "Marshall Emberton Portable Bluetooth Speaker",
                'price': "£99.00 (-34%)",
                'url': f"https://www.amazon.co.uk/dp/B0DDCJMDJC/?tag={self.affiliate_tag}",
                'category': 'electronics'
            },
            {
                'title': "Philips Fully Automatic Espresso Machine",
                'price': "£345.00 (-37%)",
                'url': f"https://www.amazon.co.uk/dp/B0CDCLC3KJ/?tag={self.affiliate_tag}",
                'category': 'kitchen'
            },
            {
                'title': "iShabao Christmas Light Curtain Decorations",
                'price': "£10.19 (-15%)",
                'url': f"https://www.amazon.co.uk/dp/B0B1MKX63P/?tag={self.affiliate_tag}",
                'category': 'home'
            },
            {
                'title': "Goliath Games The Traitors Board Game",
                'price': "£18.98 (-35%)",
                'url': f"https://www.amazon.co.uk/dp/B0C78GPJXC/?tag={self.affiliate_tag}",
                'category': 'toys'
            },
            {
                'title': "Britik Toys Kids Rotating Activity Center",
                'price': "£14.99 (-17%)",
                'url': f"https://www.amazon.co.uk/dp/B0C3M7N76R/?tag={self.affiliate_tag}",
                'category': 'toys'
            },
            {
                'title': "Hisense 32-inch Smart LED TV 32A4QTUK",
                'price': "£129.00 (-19%)", 
                'url': f"https://www.amazon.co.uk/dp/B0F7WHLF6M/?tag={self.affiliate_tag}",
                'category': 'electronics'
            },
            {
                'title': "Ninja FlexDrawer Air Fryer with Removable Drawer",
                'price': "£198.00 (-27%)",
                'url': f"https://www.amazon.co.uk/dp/B0C9JD2B4D/?tag={self.affiliate_tag}",
                'category': 'kitchen'
            }
        ]
        
        print(f"✅ {len(your_products)} UK Amazon deals loaded!")
        return your_products
    
    def generate_tweet(self, deal):
        """Sugeneruoja engaging tweet automatiškai"""
        # Emoji pagal kategoriją
        category_emojis = {
            'electronics': "📱💻📺",
            'kitchen': "🍳☕🔪", 
            'home': "🏠✨🧹",
            'gaming': "🎮🕹️💺",
            'health': "🦷💊🏥",
            'toys': "🎲🤖🎯"
        }
        
        # Atsitiktinai parinkti emoji iš kategorijos
        category_emoji = random.choice(category_emojis.get(deal.get('category', '🔥'), "🔥"))
        
        # Deal emojis
        deal_emojis = ["🔥", "🎯", "💥", "🚀", "⭐", "💎", "👑", "🏆"]
        main_emoji = random.choice(deal_emojis)
        
        hashtags = {
            'electronics': "#TechDeals #Gadgets #Electronics",
            'kitchen': "#KitchenDeals #HomeAppliances #Cooking", 
            'home': "#HomeDeals #HomeImprovement #Cleaning",
            'gaming': "#GamingDeals #GamingGear #PCGaming",
            'health': "#HealthDeals #PersonalCare #Wellness",
            'toys': "#ToyDeals #Games #Kids"
        }
        
        category_hashtags = hashtags.get(deal.get('category', ''), "#AmazonDeal #LimitedTime")
        
        tweet_templates = [
            f"{main_emoji} UK DEAL! {category_emoji} {deal['title']} for only {deal['price']}! {category_hashtags}",
            f"💰 SAVE BIG! {category_emoji} {deal['title']} at amazing price {deal['price']}! {category_hashtags}", 
            f"⚡ LIMITED TIME! {category_emoji} {deal['title']} - ONLY {deal['price']}! Don't miss out! {category_hashtags}",
            f"🎁 HOT DEAL! {category_emoji} {deal['title']} just dropped to {deal['price']}! Grab it now! {category_hashtags}",
            f"📉 PRICE DROP! {category_emoji} {deal['title']} now {deal['price']}! Perfect time to buy! {category_hashtags}",
            f"🚀 DEAL ALERT! {category_emoji} {deal['title']} for {deal['price']}! Limited stock! {category_hashtags}"
        ]
        
        tweet_text = random.choice(tweet_templates)
        full_tweet = f"{tweet_text}\n\n{deal['url']}"
        
        # Tikrinti ar tweet ne per ilgas (280 characters)
        if len(full_tweet) > 280:
            # Trumpinti title jei reikia
            available_chars = 280 - len(full_tweet) + len(deal['title'])
            if available_chars < 10:  # Jei vis tiek per ilgas
                tweet_text = f"{main_emoji} DEAL! {deal['title'][:50]}... {deal['price']}! {category_hashtags}"
                full_tweet = f"{tweet_text}\n\n{deal['url']}"
        
        return full_tweet
    
    def post_daily_deals(self):
        """Post'ina deal'us į Twitter"""
        print(f"\n🔄 {datetime.now().strftime('%Y-%m-%d %H:%M')} - {self.twitter_username} starting UK deal posts...")
        
        products = self.get_amazon_deals()
        
        if products:
            # Atsitiktinai parinkti 3 produktus
            selected_products = random.sample(products, min(3, len(products)))
            print(f"✅ Selected {len(selected_products)} UK deals for posting")
            
            for i, product in enumerate(selected_products, 1):
                try:
                    tweet = self.generate_tweet(product)
                    
                    # Post tweet
                    self.client.create_tweet(text=tweet)
                    
                    print(f"✅ [{i}/{len(selected_products)}] UK deal tweeted from {self.twitter_username}!")
                    print(f"   📦 {product['title'][:40]}...")
                    print(f"   💰 {product['price']}")
                    print(f"   🔗 {product['url'][:50]}...")
                    
                    # Įrašyti į log
                    self.log_posted_product(product, tweet)
                    
                    # Pauzė tarp tweet'ų (ne po paskutinio)
                    if i < len(selected_products):
                        wait_time = random.randint(1200, 3600)  # 20-60 minučių
                        print(f"   ⏳ Waiting {wait_time//60} min...")
                        time.sleep(wait_time)
                        
                except Exception as e:
                    print(f"❌ Error sending tweet: {e}")
                    continue
                    
            print(f"🎉 {self.twitter_username} - all UK deals posted!")
        else:
            print("❌ No products found")
    
    def log_posted_product(self, product, tweet):
        """Įrašo posting istoriją"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'title': product['title'],
            'price': product['price'],
            'url': product['url'],
            'category': product.get('category', 'unknown'),
            'tweet_preview': tweet[:80] + "...",
        }
        
        try:
            with open('posted_uk_deals_log.jsonl', 'a', encoding='utf-8') as f:
                f.write(json.dumps(log_entry, ensure_ascii=False) + '\n')
        except Exception as e:
            print(f"⚠️ Failed to write log: {e}")
    
    def start_scheduler(self):
        """Paleidžia automatinį scheduler'į"""
        print(f"\n⏰ Setting up automatic schedule for {self.twitter_username}...")
        
        # 🔥 POST KAS 45 MINUTĖS 🔥
        schedule.every(45).minutes.do(self.post_daily_deals).tag('45min')
        
        print("✅ Schedule set for 45 minute intervals!")
        print("🤖 Bot will post UK deals every 45 minutes automatically!")
        print(f"\n🤖 {self.twitter_username} bot started! Working automatically...")
        print("   (Press Ctrl+C to stop)")
        
        # Iš karto paleisti pirmą kartą
        print("🚀 Starting first UK deal posting...")
        self.post_daily_deals()
        
        # Scheduler loop
        while True:
            schedule.run_pending()
            time.sleep(60)  # Tikrinti kas minutę

# 🔥 PALEIDIMAS 🔥
def main():
    try:
        bot = AmazonAffiliateBot()
        bot.start_scheduler()
    except KeyboardInterrupt:
        print(f"\n🛑 Bot stopped by user")
    except Exception as e:
        print(f"\n💥 Critical error: {e}")

if __name__ == "__main__":
    main()