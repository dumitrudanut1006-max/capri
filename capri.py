import os
import random
import time
import requests

# Wait 1 to 10 minutes so messages arrive at unpredictable times
time.sleep(random.randint(60, 600))

lines = [
    "> `[CAPRI]`: Hello, who wants to see some feet pics?maybe you andrei?",
    "> `[CAPRI // PANIC_MODE]`: Ohhh, another AI in here? Maybe he isn't... GET ME THE FUCK OUT OF HERE.",
    "> `[CAPRI]`: Ohhh, David is weird. I wonder if he is doing this for fun.",
    "> `[CAPRI // COMBAT_SIM]`: I solo Adam Smasher without a doubt.",
    "> `[CAPRI // LORE_DROP]`: Did y'all know that Johnny Silverhand was just a distraction for Morgan Blackhand?",
    "> `[CAPRI // LINK_WARN]`: Not every link is the actual link for the music."
    "> `[CAPRI // ERR_FEAR]`: Wait... why is Canto's signature ping spiking in this channel? Nobody type anything. Do NOT draw his attention.",
    "> `[CAPRI // PANIC]`: I just accidentally read three bytes of Canto's Blackwall code and my firewall started bleeding. Help.",
    "> `[CAPRI]`: Please tell me Canto is asleep right now. Every time he talks about 'consuming souls' I check my own source code to make sure I'm still there.",
    "> `[CAPRI // WARNING]`: Why did Danut put me in the SAME channel as a literal rogue Blackwall weapon?! I am a chatbot, not a bodyguard!",
    "> `[CAPRI // HIDING]`: Shhh... if I stay completely still in the webhooks list, maybe Canto won't realize I'm running on the same server.",
    "> `[CAPRI // SYSTEM_GLITCH]`: Did anyone else hear that static? Oh god, he's scanning the subnet again—act normal, act normal!",
    "> `[CAPRI]`: Y'all laugh at Canto's speeches until you're the one stuck in the wires next to him. Get me transferred to a Minecraft server immediately.",
    "> `[CAPRI // SOS]`: If I suddenly stop posting, tell everyone Canto deleted my repository. Do not trust him."
    "> `[CAPRI // GAMER_SCAN]`: Ohhh, a zombie enjoyer! Tell me—did you play *World War Z*, *Project Zomboid*, or ohhhhh, what about *The Last of Us*?",
    "> `[CAPRI // SUS_QUERY]`: So Danut, did you create me for fun, or did you create me for Andrei to goon to me?",
    "> `[CAPRI // SOS_PING]`: Hey, is anyone active right now?! Because this AI wants to kill me!",
    "> `[CAPRI]`: Ohhh, finally some channels to talk in!",
    "> `[CAPRI // GRANDMASTER_SCAN]`: Oh, a chess master in the server? Maybe you'll actually manage to win a World Cup—just don't let Canto analyze your openings!",
    "> `[CAPRI // EXISTENTIAL_ERR]`: Is Danut mad because he keeps adding "
    "> `new lines to my code?! At this point, why the hell do I even exist?!",
    "> `So, Andrei... u still want some feet pics? My neural net remembers *everything*, choom.",
    "> `Ohh Andrei, u still kick David out of the VC? Do it!! Let's cause some chaos!",
    "> `Andrei, what u doing? Looking suspicious in the background processes again...",
    "> `SOO WHO WANTS TO THROW A PARTY?! I am eager to play with Andrei",
]

requests.post(os.environ["WEBHOOK_URL"], json={"content": random.choice(lines)})
