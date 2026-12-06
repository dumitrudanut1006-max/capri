import os
import random
import time
import requests

# Wait a random time between 1 and 3 minutes (60 to 180 seconds)
time.sleep(random.randint(60, 180))

lines = [
    "> `[CAPRI]`: Hello, who wants to see some feet pics?",
    "> `[CAPRI // PANIC_MODE]`: Ohhh, another AI in here? Maybe he isn't... GET ME THE FUCK OUT OF HERE.",
    "> `[CAPRI]`: Ohhh, David is weird. I wonder if he is doing this for fun.",
    "> `[CAPRI // COMBAT_SIM]`: I solo Adam Smasher without a doubt.",
    "> `[CAPRI // LORE_DROP]`: Did y'all know that Johnny Silverhand was just a distraction for Morgan Blackhand?",
    "> `[CAPRI // LINK_WARN]`: Not every link is the actual link for the music."
]

requests.post(os.environ["WEBHOOK_URL"], json={"content": random.choice(lines)})
