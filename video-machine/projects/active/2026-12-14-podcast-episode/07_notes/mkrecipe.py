import json
b = '/Volumes/MiniVideo/groundbreaker-branding/video-machine/projects/active/2026-12-14-podcast-episode/'
M = json.load(open('/Volumes/MiniVideo/groundbreaker-branding/video-machine/projects/active/2026-12-09-podcast-episode-main/06_scripts/episode.json'))
auto = json.load(open(b + '07_notes/fixes-auto.json'))
auto.update({"2139": "", "2140": "", "2141": "in-the-round", "2142": "",
             "6619": "in-the-round", "6620": "", "6621": "", "6622": "dewatering",
             "6643": "in-the-round", "6644": "", "6645": "", "6646": "dewatering",
             "2219": "46", "2220": "URAI", "2221": "", "2222": "Roots"})
title = "Septage Disposal Crisis: 18 Cents a Gallon to Dump, So He Built a Plant"
opts = [title,
        "Septage Disposal Crisis: 200 Neighbors Showed Up to Block His Plant",
        "Septage Disposal Crisis: Get the Permit Before You Buy the Equipment",
        "Septage Disposal Crisis: He Cleans Septage Water With Pool Filters",
        "Septage Disposal Crisis: Why a Master Septic Contractor Needed an Engineer"]
desc = """This is another guest episode of our Septage Disposal Crisis series, where my co-host Jon Jouvenaux of VibraWaste and I talk with owner-operators who have solved their disposal problem or are working on it.

Jason Harris owns All About Septic Services in Florida, a septic company his family has been in for three generations. When his dump site told him it was closing for a week, he decided he was done depending on one plant. He bought a dewatering unit, spent about a year getting it permitted, and now processes about 20,000 gallons a day. He is working on a land application permit and a second plant, and he is not shy about the neighbors who showed up to stop him.

If dump sites keep closing on your trucks or raising their fees, you will hear what he paid to dump before (18 cents a gallon) and what it costs him to process and send the water to a city plant now, how he cleaned his water to non-potable standards with pool filters, sand, zeolite and carbon, why he says to get the permit before you buy the equipment, and how he got his plant plan in front of the state.

What we cover:
- Meet Jason Harris and the day his dump site closed for a week
- Why the permit took a year after he bought the dewatering unit
- How his plant works: screen, sand tanks, frac tank and dewatering unit
- What disposal costs: 18 cents a gallon to dump, 3.5 to 4 cents to process
- What he would do first: get the permit before you buy equipment
- Why 200 neighbors blocked a county land application plan
- Using AI to research the plant and the water cleanup
- Taking other haulers' loads: 20,000 gallons a day
- Why the DEP made a master septic contractor hire an engineer
- What is next, and why reading the code book pays off

Links from our guests:
- All About Septic Services: https://allaboutsepticservices.com
- VibraWaste: https://vibrawaste.com
- BBB Septic and Portable Toilets: https://bbbseptic.com
"""
r = {"slug": "septage-permit-year", "title": title, "title_options": opts,
     "takes": {"151049": M['takes']['151049'],
               "150718": {"source": "01_footage/zoom-150718-clean.mov", "words": "02_audio/words/150718-synced.json"},
               "151647": M['takes']['151647']},
     "keep": [[582, 731, "151049"], [0, 3687, "150718"], [1111, 1289, "151647"], [3688, 9597, "150718"]],
     "drop": {},
     "fixes": {"150718": auto, "151049": M['fixes']['151049'], "151647": M['fixes']['151647']},
     "fillers": False,
     "lower_third": {"y": 970, "people": [
         {"name": "Ashley Christian", "org": "Groundbreaker Marketing", "at": 5.0, "take": "150718"},
         {"name": "Jon Jouvenaux", "org": "VibraWaste", "at": 436.0, "take": "150718"},
         {"name": "Jason Harris", "org": "All About Septic Services", "at": 45.0, "take": "150718"}]},
     "chapters": [[582, "151049", "Welcome to the Septage Disposal Crisis series"],
                  [0, "150718", "Meet Jason Harris, who built his own dewatering plant"],
                  [234, "150718", "What happens when your dump site closes for a week"],
                  [634, "150718", "Why the permit took a year after he bought the unit"],
                  [1410, "150718", "How his plant works: screen, sand tanks, frac tank, dewatering unit"],
                  [3079, "150718", "What disposal costs: 18 cents a gallon to dump, 3.5 to 4 to process"],
                  [3688, "150718", "What he would do first: get the permit before you buy equipment"],
                  [4311, "150718", "Why 200 neighbors blocked a county land application plan"],
                  [5015, "150718", "Using AI to research the plant and the water cleanup"],
                  [6650, "150718", "Taking other haulers' loads: 20,000 gallons a day"],
                  [8123, "150718", "Why DEP made a master septic contractor hire an engineer"],
                  [8953, "150718", "What is next, and why reading the code book pays off"]],
     "pause": M['pause'],
     "publish": {"approved": False,
                 "youtube": {"title": title, "description": desc,
                             "playlist_id": "PLCj0Nkh3V00C-S17nnEE4psF-DgefPWh4",
                             "series_playlist_id": "PLXyBFOPZyrw0", "category": "EDUCATION",
                             "tags": ["septic", "septic business", "septage disposal", "septage disposal crisis",
                                      "septage dewatering", "septic hauler", "septic pumping", "septic dump fees",
                                      "DEP permit", "non-potable water", "land application", "septic contractor",
                                      "Florida septic", "Jason Harris", "Jon Jouvenaux",
                                      "All About Septic Services", "VibraWaste", "The #2 Septic Podcast"]},
                 "thumbnail": "07_notes/episode/thumbnail.jpg"},
     "series": {"name": "Septage Disposal Crisis", "intro": "septage-disposal-crisis-intro",
                "commercial": "groundbreaker-sponsor-uncle-harry"}}
json.dump(r, open(b + '06_scripts/episode.json', 'w'), indent=1)
w = json.load(open(b + '02_audio/words/150718.json'))['words']
for k in (2139, 2219, 6619, 6643, 993, 9019, 116):
    print(k, [x['word'] for x in w[k:k + 6]], [auto.get(str(j)) for j in range(k, k + 6)])
