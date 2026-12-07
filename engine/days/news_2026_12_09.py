# The Noggin Times, Wednesday Dec 9, 2026 (cinematic news6 look). Every fact checked against the linked page on 2026-12-07.
# Photos read in the built-in browser (canvas, no downloads): NASA images from science.nasa.gov, the rest from Wikimedia Commons.
P = "assets/photos/2026-12-09/"

ITEMS = [
    dict(text="NASA's newest space telescope just sent back its first pictures.",
         detail="One shows the heart of our galaxy, with over 300 million stars.",
         vo=["NASA's new Roman Space Telescope just sent back its first pictures.",
             "One shows the heart of our galaxy, with over 300 million stars, captured in under a day."],
         photo=P + "galcen.jpg", credit="Milky Way core, Roman Space Telescope | NASA, STScI, Caltech/IPAC",
         explain_photo=P + "sfr.jpg", explain_credit="Star-forming region near the Milky Way core | NASA, STScI, Caltech/IPAC",
         source=dict(outlet="NASA", date="December 7, 2026",
                     headline="NASA's Roman Reveals Milky Way Heart, Home of Monster Black Hole",
                     url="science.nasa.gov", link="https://science.nasa.gov/missions/roman-space-telescope/nasas-roman-reveals-milky-way-heart-home-of-monster-black-hole/")),
    dict(text="The most famous Velociraptor was never just one dinosaur.",
         detail="A new study splits it into four species. Three are new to science.",
         vo=["The most famous Velociraptor was never just one dinosaur.",
             "A new study splits it into four species, and three of them are new to science."],
         photo=P + "raptor.jpg", credit="Velociraptor fossil from Mongolia | Eden, Janine and Jim / CC BY 2.0",
         explain_photo=P + "gobi.jpg", explain_credit="Bayanzag, Gobi Desert, Mongolia | Bernard Gagnon / CC0",
         source=dict(outlet="National Geographic", date="December 7, 2026",
                     headline="The Most Famous Velociraptor Was Never Just One Species",
                     url="nationalgeographic.com", link="https://www.nationalgeographic.com/science/article/velociraptor-mongoliensis-four-species")),
    dict(text="A bush baby tried to sneak into a Portuguese cafe in South Africa.",
         detail="Security joked it was a break-in. It ran off before they could find it.",
         vo=["A bush baby was caught trying to get into a closed Portuguese cafe in South Africa.",
             "Security joked it was an attempted break-in. It ran off, and nothing was damaged."],
         photo=P + "bushbaby.jpg", credit="A thick-tailed bush baby | Bernard Dupont / CC BY-SA 2.0",
         explain_photo=P + "cappuccino.jpg", explain_credit="A cappuccino | Kgbo / CC BY-SA 4.0",
         source=dict(outlet="UPI", date="December 4, 2026",
                     headline="Watch: Bush baby caught on camera trying to enter cafe",
                     url="upi.com", link="https://www.upi.com/Odd_News/2026/12/04/safrica-bush-baby-cafe/2621796408913/")),
]

BRIEFS = [[
    dict(cat="Music", title="Bad Bunny is Spotify's top artist for a record fifth time",
         text="Over 19.5 billion streams in 2026.",
         vo="Bad Bunny is Spotify's top artist of the year, for a record fifth time.",
         photo=P + "headphones.jpg", credit="Studio headphones | Melissa Ursula Dawn Goldsmith / CC BY-SA 4.0",
         source=dict(outlet="Spotify", date="Dec 2", link="https://newsroom.spotify.com/2026-12-02/2026-wrapped-bad-bunny-global-top-artist/")),
    dict(cat="Cars", title="Hyundai opened a factory that can build 200,000 EVs a year",
         text="In Ulsan, South Korea. The first car made there is the Genesis GV90.",
         vo="And Hyundai opened a new factory in Korea that can build up to 200,000 electric cars a year.",
         photo=P + "gv90.jpg", credit="Genesis GV90 | Damian B Oh / CC BY-SA 4.0",
         source=dict(outlet="Hyundai", date="Dec 3", link="https://www.hyundai.com/worldwide/en/newsroom/detail/0000001316")),
]]

_src = [(i["source"]["outlet"], i["source"]["link"]) for i in ITEMS] + [(b["source"]["outlet"], b["source"]["link"]) for pg in BRIEFS for b in pg]
_sources = "\n".join(f"- {o}: {l}" for o, l in _src)
_photos = "\n".join(f"- {i['credit']}\n- {i['explain_credit']}" for i in ITEMS) + "\n" + "\n".join(f"- {b['credit']}" for pg in BRIEFS for b in pg) + "\n- Roman Space Telescope, illustration | NASA / Public domain"

NEWS = [dict(
    title="300 million stars in one photo, and more 🔭 #shorts",
    vo_open="Here's the news you missed this week.",
    open_photo=P + "roman.jpg", open_credit="Roman Space Telescope, illustration | NASA / Public domain",
    cats=["Space", "Dinosaurs", "Animals", "Music"],
    vo_outro="That's the news. Follow so you don't miss the next one.",
    items=ITEMS, briefs=BRIEFS,
    description=("NASA's new telescope photographed 300 million stars at the heart of our galaxy, Velociraptor turned out to be four species, and a bush baby tried to break into a cafe. Here's the news you missed this week.\n\n"
                 "Sources:\n" + _sources + "\n\nPhotos:\n" + _photos + "\n\n#shorts #news #thisweek #noggin"),
)]
