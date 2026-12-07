"""Source of truth for the catalog. Edit the add(...) lines, then run:  python3 tools/catalog.py
It rewrites the CATALOG block inside index.html. Quality (q) is a per-channel estimate plus a small bonus."""
import json,re
SSS='Super Simple Songs'; CC='ChuChu TV Hindi'; IB='Infobells Hindi'; SE='Sesame Street India'; VN='Vlad and Niki Hindi'
Q={SSS:88,CC:80,IB:78,SE:85,VN:60}
rows=[]
def add(cat,sub,lang,ch,items,energy='medium',level=1,bonus=0):
    for it in items:
        vid,secs,title=it[0],it[1],it[2]
        e=it[3] if len(it)>3 else energy
        lv=it[4] if len(it)>4 else level
        rows.append(dict(id=vid,cat=cat,sub=sub,lang=lang,level=lv,secs=secs,energy=e,q=Q[ch]+bonus,ch=ch,t=title))

# Version 2 catalog
add(1, 'animals', 'en', SSS, [
    ('l7QHIxqi6kM', 138, 'I Love My Pet'),
    ('LormeVxHyQ4', 139, 'Little Robin Redbreast', 'calm'),
    ('j9PpVDuoVAo', 217, 'I’m a Baby Fish'),
    ('_Ir0Mc6Qilo', 217, 'Yes, I Can!'),
    ('lryk31wxqlQ', 162, 'Hello Little Baby Sparrows', 'calm'),
])

add(1, 'animals', 'hi', IB, [
    ('-ghQ7K-FpOE', 138, 'Titli Rani: the butterfly', 'calm'),
    ('gAM6v3BkjYE', 108, 'Hathi Raja, where are you going?'),
    ('w0UybRw5ojk', 151, 'Meri Gaiya: the cow comes home'),
])

add(1, 'animals', 'hi', SE, [
    ('Oa2KSolVvZA', 129, 'Animals on the farm: sing along'),
])

add(1, 'body', 'en', SSS, [
    ('666UZRBO5q8', 139, 'My Teddy Bear'),
    ('3ahpruY9eYM', 117, 'With My Heart', 'calm'),
])

add(1, 'colours', 'en', SSS, [
    ('ZZiTNJ6QleA', 179, 'My Yellow Car'),
    ('bqhInQRrc08', 129, 'Rainbow Song'),
])

add(1, 'colours', 'hi', SE, [
    ('fKyUCMCJfhs', 306, 'Elmo explores colours'),
])

add(1, 'family', 'en', SSS, [
    ('yDua9ms9_eg', 147, 'The People In My Family'),
    ('ecm9HEFcfdQ', 128, 'The Family Tree'),
])

add(1, 'family', 'hi', IB, [
    ('8uGPFTzXNKY', 115, 'Naani Naani', 'calm'),
    ('IWwkmqV5XZU', 101, 'Visiting Dada and Dadi'),
    ('-wfXDXi5Js8', 93, 'Chitti and Chinnu: my family'),
])

add(1, 'food', 'en', SSS, [
    ('UXt2bNp77u0', 138, 'If You Like Pasta'),
    ('r5WLXZspD1M', 196, 'Apples & Bananas'),
])

add(1, 'food', 'hi', IB, [
    ('bixfbRRPAXM', 97, 'Sweet delicious fruits'),
    ('on66nU53Edo', 90, "Jalebis in Grandma's kitchen"),
    ('ZldA74hDiu4', 186, "Samosas in Nani's kitchen"),
])

add(1, 'vehicles', 'en', SSS, [
    ('DO41xyuo1MM', 175, 'The Train Song'),
    ('BdrZWu2dZ4c', 145, 'Driving In My Car'),
])

add(1, 'vehicles', 'hi', IB, [
    ('jEULc_mVebQ', 164, 'Chuk Chuk: the train driver'),
])

add(1, 'vehicles', 'hi', SE, [
    ('CSTMR1GGvrw', 307, 'Elmo finds things with wheels'),
])

add(2, 'action', 'en', SSS, [
    ('494e4txpwSg', 111, 'The Jellyfish', 'lively'),
    ('iDVJZlr3LM0', 177, 'Teddy Bear, Teddy Bear', 'lively'),
    ('5CI29h-AXDM', 170, 'Pop The Bubbles', 'lively'),
    ('EHaoEKcuX0g', 117, 'Here We Go Looby Loo', 'lively'),
], bonus=2)

add(2, 'action', 'hi', CC, [
    ('Ym_BrueuZYA', 170, 'Yoga time with Baby Taku', 'calm'),
    ('XbqRo2wxZsY', 292, 'Vegetable dance party'),
])

add(2, 'calm', 'en', SSS, [
    ('ij_eHTvhIlE', 206, 'Beddy-Bye Butterfly', 'calm'),
    ('GbdEhhxyBo4', 132, 'Good Night Sleep Tight', 'calm'),
    ('FSZ9Wy0o4ww', 216, 'Five Little Chicks', 'calm'),
    ('Yq6qYbwqAk8', 165, 'Nap Time', 'calm'),
    ('chxQb4YRC2U', 124, 'Are You Sleeping, Baby Bear?', 'calm'),
    ('f_raDpgx_3M', 144, 'Hush Little Baby', 'calm'),
    ('1jX8XyYvtWs', 159, 'Rock-A-Bye Little One', 'calm'),
])

add(2, 'calm', 'hi', CC, [
    ('_uX0yJjtJ_s', 119, 'Are you sleeping, baby?', 'calm'),
])

add(2, 'calm', 'hi', IB, [
    ('Qp1nAiHxiIE', 238, 'So Ja Mere Lal', 'calm'),
    ('BUhZkDy5O6A', 177, 'Aa Re Mere Munne', 'calm'),
    ('Eva_rCjZKb8', 132, 'Nindiya Rani', 'calm'),
    ('WtP6y7pcS3Y', 110, 'Chanda Mama Dur Ke', 'calm'),
])

add(2, 'calm', 'hi', SE, [
    ('XbskuSZE9JU', 144, 'Count, breathe and relax', 'calm'),
])

add(2, 'rhymes', 'en', SSS, [
    ('BcxMAA32nbM', 217, 'Toodly Doodly Doo'),
    ('fXFg5QsTcLQ', 127, 'The Muffin Man'),
    ('E-krsNziXEw', 109, 'The Farmer In The Dell'),
])

add(2, 'rhymes', 'hi', IB, [
    ('Z2qIHCXsrF0', 132, 'Chal Mere Ghode Tik Tik'),
    ('Zynm47E--Zw', 95, 'Chalo Chalein Naani Ke Ghar', 'calm'),
])

add(3, 'counting', 'en', SSS, [
    ('TdDypyS_5zE', 172, 'Ten In The Bed'),
    ('0lS9btv3GVk', 327, '10 Apples On My Head', 'medium', 2),
    ('TtX8yVEF0-w', 183, 'Five Little Speckled Frogs'),
    ('_djvsC6ekTY', 142, 'Five Spotted Dogs'),
    ('efMHLkyb7ho', 98, 'One Potato, Two Potatoes'),
    ('V5Bs9xydba0', 126, 'Here Is The Beehive'),
], bonus=2)

add(3, 'counting', 'hi', IB, [
    ('BfFEd8IvKXE', 179, 'Count ten vegetables on the bus'),
    ('39vJJf-oNyY', 168, 'Ek do teen chaar'),
    ('5QUH_9ZYjXw', 102, 'Ek do, ek do: count along'),
    ('QQU59n5EqCU', 291, 'Five little toys at play'),
], bonus=2)

add(3, 'counting', 'hi', SE, [
    ('AbAszBHdwiY', 307, 'Count with Elmo'),
    ('hi9XtpFwffA', 131, 'Tap the numbers five and six'),
    ('rFISY3pRuBk', 131, 'Tap the numbers seven and eight', 'medium', 2),
], bonus=2)

add(3, 'letters', 'hi', SE, [
    ('m_AS9C6JIhM', 306, 'Elmo explores letters'),
], bonus=2)

add(3, 'opposites', 'en', SSS, [
    ('lsuqa9U3wik', 136, 'Open Shut Them 4', 'medium', 2),
    ('DzA1VQL1oME', 149, 'Open Shut Them #2'),
], bonus=2)

add(3, 'opposites', 'hi', IB, [
    ('YvNptuEOlpo', 139, 'Walk quickly, walk slowly'),
], bonus=2)

add(3, 'shapes', 'en', SSS, [
    ('ZMbtivZAbwI', 169, 'Star Light, Star Bright'),
], bonus=2)

add(3, 'shapes', 'hi', IB, [
    ('vJ7_OGxfcdE', 103, 'Mummy ki roti gol gol: finding circles'),
], bonus=2)

add(3, 'shapes', 'hi', SE, [
    ('HcNYcjqCKg8', 307, 'Elmo explores shapes'),
], bonus=2)

add(4, 'stories', 'en', SSS, [
    ('KCLjdL8g-8s', 143, 'The Bear Went Over The Mountain'),
    ('EFj0K38sPmA', 107, 'Jack & Jill'),
    ('UK6UNRnbfnw', 165, "There's A Hole In The Bottom Of The Sea", 'medium', 2),
    ('nFxAiWkSePk', 201, 'A Sailor Went To Sea', 'medium', 2),
    ('bebLde5kcqo', 182, 'Three Little Kittens'),
])

add(4, 'stories', 'hi', IB, [
    ('mAsugUMgdag', 112, "A mouse in Chitti's house", 'medium', 2),
    ('HnWsV6eVd4U', 362, 'A picnic with fruit', 'medium', 2),
    ('NosXgUVcWiU', 416, 'The helping engine', 'medium', 2),
    ('eTNuKyxcLrE', 151, 'Grandma, tell me a story', 'calm', 2),
    ('3JFRZgal_r4', 131, 'Chitti and Pappu visit the fair', 'medium', 2),
    ('cp6N34hpET4', 118, 'Lalaji makes rotis', 'medium', 2),
    ('oLktPVH2Gas', 285, 'School holidays with grandparents', 'medium', 2),
])

add(4, 'stories', 'hi', SE, [
    ('jwz1jPsdObs', 333, 'Elmo learns to wait for his gift'),
    ('_HCj2m4QPgg', 379, 'Chamki and her friends share'),
])

add(5, 'thinking', 'en', SSS, [
    ('uBweptmCYZg', 139, 'Our Listening Ears'),
    ('UKNiCMrd3nU', 106, 'What’s This? What’s That?'),
    ('UxyN-HgosQ8', 193, 'Where Is Baby?'),
    ('Vu0-98fgnRo', 136, 'Who Took The Cookie? (Farm Animals Version)'),
    ('Tm__D2tDJLk', 152, 'Down By The Bay #3', 'medium', 2),
    ('13mftBvRmvM', 162, 'Do You Like Lasagna Milkshakes?'),
    ('EifnWKPSwBE', 128, 'Peekaboo Achoo!'),
    ('BIgQ0UQIkqo', 92, 'Peekaboo Playground'),
], bonus=4)

add(5, 'thinking', 'hi', IB, [
    ('dvcekj8eiLE', 294, 'Guess the farm animal sounds'),
], bonus=2)

add(5, 'thinking', 'hi', SE, [
    ('RVbb6wKcBPc', 463, 'Rectangle hide-and-seek', 'medium', 2),
    ('uF9QHok0DyY', 187, 'I spy yellow with Elmo and Abby'),
    ('oxcxKeg-TUg', 215, 'I spy a rainbow'),
    ('GSfoGuAgZzA', 243, 'Who is the doctor?'),
], bonus=3)

add(6, 'create', 'en', SSS, [
    ('jdg50KzCR9w', 114, 'Pat-A-Cake'),
    ('eREwH764WGM', 141, 'Mixing Colors'),
    ('VaARSaHa5GA', 146, 'Flap Your Wings Together'),
    ('QSzrgQ-pMZM', 181, 'Pass The Beanbag'),
    ('1h6F-YngTi0', 204, 'When The Band Comes Marching In'),
    ('pDuaaEq7rk4', 137, 'Wind The Bobbin Up'),
], bonus=2)

add(6, 'create', 'hi', CC, [
    ('o5IdqI2otT4', 283, 'Play restaurant at home'),
], bonus=2)

add(6, 'create', 'hi', IB, [
    ('oCUAYaEbmek', 96, 'Pretend train play'),
    ('gvvZAHgkPpE', 121, 'Clap your hands along'),
    ('Nru-1L6iCtM', 118, 'The house that Chitti built'),
    ('9dzdkvplgJ4', 219, 'Chef Chitti: pretend to cook'),
    ('Jz_J9Nw7knU', 308, 'Chitti runs a pretend fruit stall'),
    ('MzcR20Ya0jk', 327, 'Chitti plays doctor'),
], bonus=2)

add(6, 'create', 'hi', SE, [
    ('5cIU7vv9tyk', 307, 'Paint with Elmo'),
    ('k9ZfI49qiOY', 307, 'Elmo explores crafts'),
], bonus=2)

add(7, 'world', 'en', SSS, [
    ('xbSSm_p782c', 252, 'Walking In The Forest'),
    ('CEFL-4weVsI', 151, 'Sunny Day (Come And Play With Me)'),
    ('Nktg1Wjs4l4', 156, 'And The Green Grass Grew'),
    ('7pMEQsk3c5Y', 123, 'Down In The Deep Blue Sea'),
    ('C_Sc5ZjdfFI', 179, 'The Seasons Song', 'medium', 2),
    ('9PAQzsYmCKU', 142, 'When We Go Camping'),
    ('EgiQ6GliTrI', 190, 'Butterfly Ladybug Bumblebee'),
    ('5rdlXji2jR0', 192, 'When I Grow Up'),
])

add(7, 'world', 'hi', CC, [
    ('vOeDezhxb4o', 173, "The builders' bus"),
])

add(7, 'world', 'hi', IB, [
    ('-fjEsxZIVbk', 300, 'Picnic and camping'),
    ('i0zGSs8HMUE', 92, 'Pani Barsa: listen to the rain', 'calm'),
    ('N-V_omSSi4M', 127, 'Mausam Hua Garam: a hot day'),
])

add(7, 'world', 'hi', SE, [
    ('dGarU0_ErvQ', 307, 'Elmo explores books', 'calm'),
])

add(8, 'feelings', 'en', SSS, [
    ('qQJroIl5jWU', 194, 'Everything Is Going To Be Alright', 'calm'),
    ('AT8qLCmseuE', 122, 'This Is The Way We Make Friends'),
    ('SpzLA-w1I8s', 110, 'The More We Get Together', 'calm'),
    ('AIgJJV6-stM', 194, 'I Love My Family', 'calm'),
    ('h3C47MHwZXI', 168, 'Here You Are, Thank You'),
])

add(8, 'feelings', 'hi', IB, [
    ('TjXIfeBkv8Q', 97, 'Mera Sabse Achha Dost: my best friend', 'calm'),
])

add(8, 'feelings', 'hi', SE, [
    ('kXbtBGeS3Jo', 119, 'Small acts of kindness', 'calm'),
])

add(8, 'routines', 'en', SSS, [
    ('v1YjJmMvnOw', 119, 'This Is The Way We Go To Bed', 'calm'),
    ('1GDFa-nEzlg', 115, 'This Is The Way We Get Dressed'),
    ('PIWYVP6hBEM', 128, 'Scrubbity Rubbity Doo'),
    ('K53J44ioDxI', 110, "Good Morning It's Such A Beautiful Day"),
    ('AsZwvuUmHGU', 188, 'Put On Your Boots'),
])

add(8, 'routines', 'hi', IB, [
    ('NL8Z-jEIa-Q', 106, 'Aloo Kachaloo crosses the road'),
    ('2of70zlZrD4', 324, 'Getting ready for the school bus'),
    ('CRSopnJBAmk', 108, 'Tidy up together'),
    ('KyNbupX18Is', 122, 'Time for a bath'),
    ('-0h_ktBkVvI', 94, 'Roz Savere: morning habits'),
])

add(8, 'routines', 'hi', SE, [
    ('giNYn7VdSbE', 289, 'Elmo makes his bed'),
])

add(9, 'treat', 'hi', VN, [
    ('7c_7GRcn5Ms', 299, 'Chris and Mum harvest strawberries and vegetables', 'lively'),
    ('koiKYbjzqSU', 284, 'Chris and Mum feed the farm animals', 'lively'),
    ('FJgf964m2vo', 256, "Vlad and Niki's first day at school", 'lively'),
    ('PKXZZWkJM1s', 334, 'Learn school bus rules with friends', 'lively'),
    ('mK_HTvP_whQ', 273, 'Nikita helps Vlad learn good habits', 'lively'),
])

ids=[r['id'] for r in rows]
assert len(ids)==len(set(ids)),[i for i in ids if ids.count(i)>1]
assert all(re.fullmatch(r'[A-Za-z0-9_-]{11}',i) for i in ids)
from collections import Counter
print('total',len(rows),'by cat',sorted(Counter(r['cat'] for r in rows).items()),'lang',Counter(r['lang'] for r in rows),'calm',sum(r['energy']=='calm' for r in rows))
js=json.dumps(rows,ensure_ascii=True,separators=(',',':')).replace('},{','},\n    {')
import os
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','index.html')
s=open(p,encoding='utf-8').read()
s2=re.sub(r'/\*CATALOG_START\*/.*?/\*CATALOG_END\*/',lambda m:'/*CATALOG_START*/'+js+'/*CATALOG_END*/',s,flags=re.S)
assert '/*CATALOG_START*/' in s, 'CATALOG markers missing from index.html'
open(p,'w',encoding='utf-8').write(s2)
print('catalog written into index.html')
