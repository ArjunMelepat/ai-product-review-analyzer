ASPECTS = {
    "Camera": [
        "camera",
        "photo",
        "video",
        "portrait",
        "zoom"
    ],

    "Battery": [
        "battery",
        "charging",
        "charge",
        "mah"
    ],

    "Performance": [
        "performance",
        "processor",
        "chip",
        "gaming",
        "speed",
        "lag"
    ],

    "Display": [
        "display",
        "screen",
        "brightness",
        "oled",
        "refresh"
    ],

    "Price": [
        "price",
        "cost",
        "expensive",
        "cheap",
        "value"
    ]
}


def extract_aspects(text):

    text = text.lower()

    found = []

    for aspect, words in ASPECTS.items():

        for word in words:

            if word in text:
                found.append(aspect)
                break

    return found


CATEGORY_ASPECTS = {
    "smartphone": ASPECTS,
    "phone": ASPECTS,
    "laptop": {
        "Battery": ["battery", "charging", "mah"],
        "Performance": ["processor", "cpu", "ram", "speed", "performance"],
        "Display": ["screen", "display", "resolution", "brightness"],
        "Keyboard": ["keyboard", "keys", "typing"],
        "Price": ["price", "cost", "value", "expensive", "cheap"]
    },
    "headphone": {
        "Sound": ["sound", "bass", "treble", "audio", "quality"],
        "Comfort": ["comfortable", "fit", "ear", "pressure"],
        "Battery": ["battery", "charging"],
        "Connectivity": ["bluetooth", "wireless", "connection", "pairing"]
    },
    "tv": {
        "Picture": ["picture", "hdr", "resolution", "4k", "oled", "lcd"],
        "Sound": ["sound", "speaker", "audio"],
        "Smart TV": ["apps", "netflix", "android", "smart"],
        "Price": ["price", "value", "expensive", "cheap"]
    },
    "camera": {
        "Image Quality": ["image", "photo", "resolution", "sensor", "dynamic"],
        "Lens": ["lens", "zoom", "aperture"],
        "Battery": ["battery"]
    },
}


def get_aspect_map_for_product(product_name: str):
    """Return an aspect mapping appropriate for the product name.

    Falls back to a generic mapping when no specific category is matched.
    """
    if not product_name:
        return ASPECTS

    pn = product_name.lower()

    for key, mapping in CATEGORY_ASPECTS.items():
        if key in pn:
            return mapping

    # try loose keyword matching for common product types and brands
    keywords = {
        "phone": "phone",
        "smart": "smartphone",
        "laptop": "laptop",
        "notebook": "laptop",
        "macbook": "laptop",
        "thinkpad": "laptop",
        "xps": "laptop",
        "surface": "laptop",
        "headphone": "headphone",
        "headphones": "headphone",
        "earbuds": "headphone",
        "airpods": "headphone",
        "tv": "tv",
        "television": "tv",
        "camera": "camera",
        "dslr": "camera",
        "mirrorless": "camera",
        "nikon": "camera",
        "canon": "camera",
    }

    for k, cat in keywords.items():
        if k in pn:
            return CATEGORY_ASPECTS.get(cat, ASPECTS)

    # generic aspects for unknown products
    return {
        "Quality": ["quality", "durable", "durability", "reliable"],
        "Price": ["price", "cost", "expensive", "cheap", "value"],
        "Features": ["feature", "function", "option", "support"],
        "Support": ["support", "warranty", "service", "repair"]
    }


def extract_aspects(text, product_name: str = None):
    """Extract aspects from text using a product-specific aspect map.

    If `product_name` is provided, aspect categories will be chosen based
    on the product; otherwise defaults to smartphone aspects.
    """
    mapping = get_aspect_map_for_product(product_name)

    text = text.lower()
    found = []

    for aspect, words in mapping.items():
        for word in words:
            if word in text:
                found.append(aspect)
                break

    return found