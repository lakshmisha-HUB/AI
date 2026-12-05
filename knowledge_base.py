
# knowledge_base.py

WASTE_KNOWLEDGE = {
    "Biodegradable": {
        "description": "Waste that decomposes naturally.",
        "examples": [
            "banana peel", "vegetable waste", "food waste",
            "fruit peel", "tea leaves", "coffee grounds",
            "eggshell", "dry leaves", "garden waste"
        ],
        "recommendation": (
            "Place in the wet waste bin. Compost it where facilities "
            "are available."
        ),
        "color": "#239B56"
    },

    "Recyclable": {
        "description": "Waste that can be processed and reused.",
        "examples": [
            "paper", "cardboard", "newspaper", "plastic bottle",
            "glass bottle", "metal can", "aluminium can", "jar"
        ],
        "recommendation": (
            "Keep the item clean and dry and send it for recycling "
            "according to local collection rules."
        ),
        "color": "#2471A3"
    },

    "E-Waste": {
        "description": "Discarded electrical and electronic items.",
        "examples": [
            "mobile phone", "charger", "battery", "laptop",
            "keyboard", "mouse", "cable", "earphone", "computer"
        ],
        "recommendation": (
            "Do not put it in ordinary household waste. "
            "Give it to an authorised e-waste collection centre."
        ),
        "color": "#8E44AD"
    },

    "Hazardous": {
        "description": "Waste that may contain harmful substances.",
        "examples": [
            "paint", "pesticide", "chemical", "acid",
            "solvent", "bleach", "cleaner", "fluorescent lamp"
        ],
        "recommendation": (
            "Keep it separate and use an authorised hazardous-waste "
            "collection service. Avoid direct contact."
        ),
        "color": "#D4AC0D"
    },

    "General": {
        "description": "Residual waste that cannot normally be recycled.",
        "examples": [
            "chip packet", "wrapper", "dust", "diaper",
            "sanitary waste", "contaminated packaging"
        ],
        "recommendation": (
            "Place in the residual waste stream according to "
            "local municipal disposal rules."
        ),
        "color": "#7F8C8D"
    }
}
