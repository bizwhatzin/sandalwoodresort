"""Words and photos for the landing page. Edit here; the template follows."""

# Ask guests for their phone number in the enquiry form. Without it there is no way to reply to them.
ASK_GUEST_PHONE = True


def photo(slug, alt, tall=False):
    """Set tall=True for upright photos, so the page keeps the right space while they load."""
    return {"small": f"resort/img/{slug}-800.webp", "large": f"resort/img/{slug}-1600.webp", "alt": alt,
            "width": 1200 if tall else 1600, "height": 1600 if tall else 1200}


# Only what the resort's own posters state. First word picks the icon in _icon.html.
OFFERS = [
    ("bed", "Comfortable stay"),
    ("hills", "Stunning hill views"),
    ("water", "Views of Anayirangal Dam"),
    ("tree", "Sandalwood plantation within the resort"),
    ("leaf", "Serene greenery"),
    ("lotus", "Relaxing ambience"),
    ("cup", "Stay, dine, unwind, rejuvenate"),
]

SEAFOOD = ["Fresh prawns", "Crab masala", "Fresh fish fry", "Squid fry", "Seafood platter", "Kerala special fish curry"]

# Cropped from the resort's poster. Replace both files with an original photo when you have one.
BUILDING = photo("building", "The resort building on the hillside: white walls, green roof and long balconies")
BUILDING.update(width=1184, height=816)

GALLERY = [
    BUILDING,
    photo("valley", "Forest valley and a long ridge of hills under a wide sky"),
    photo("terrace", "Open terrace with white tables facing the hills", tall=True),
    photo("corner-room", "Double bed under a wooden ceiling, with a balcony door open to the hills"),
    photo("deck", "Wooden balcony with long shadows and hills beyond the railing"),
    photo("window-bed", "Double bed below a window that frames the hills"),
    photo("hills", "Hills and forest seen along the side of the house"),
    photo("sitting-room", "Sitting room with a long wooden bench and shuttered windows"),
    photo("veranda", "Long veranda with a wooden floor and ceiling", tall=True),
    photo("room-blue", "Bright bedroom with a wooden floor"),
    photo("stairs", "Outdoor stairs with the hills behind", tall=True),
]

NEARBY = [
    ("Anayirangal reservoir", "Boat rides on the water, with tea on one bank and forest on the other. "
     "Wild elephants come down to drink here."),
    ("Kolukkumalai tea estate", "High tea slopes, known for watching the sun come up."),
    ("Chinnakanal and Power House Waterfalls", "A steep rock waterfall, about 7 km from Anayirangal."),
    ("Lockhart Gap", "A viewpoint on the road from Munnar, good for a stop on the way in."),
    ("Mathikettan Shola National Park", "Protected hill forest near the reservoir."),
    ("Chathurangapara", "A windy ridge lined with wind turbines, looking down over the farmland of Tamil Nadu."),
    ("Kattadipara, Idukki", "A quiet hilltop for people who like a trek. The last part of the way is rough."),
    ("Suspension bridge near Munnar", "A hanging bridge to walk across, with the river below."),
    ("Ramakkalmedu", "One of the windiest hilltops in Idukki, known for its giant Kuravan and Kurathi statue."),
    ("Kambam grape gardens, Theni", "Vineyards on the Tamil Nadu side of the hills, where you can walk among the vines."),
]

ROUTE = [
    ("Munnar town", "Start on the road towards Pooppara and Thekkady."),
    ("Lockhart Gap", "Tea gardens on the slopes, then the rock-cut Gap Road."),
    ("Chinnakanal", "About 15 km from Munnar."),
    ("Anayirangal Dam", "About 22 km from Munnar, with tea down to the water."),
    ("Sandalwood Resorts", "At Sankarapandyanmedu. Call us for the last turn."),
]
