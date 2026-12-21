"""Weed knowledge base: names, precautions and control methods.

The keys in WEEDS must match the species names the model predicts
(see species_class_names.json) exactly, including punctuation, or the
app falls back to the generic advice. The 9 keys below are the 9 weed
classes of the 12-species model (the other 3 classes are crops).

NOTE: No herbicide doses are given here. Always confirm product, dose
and timing with your local Krishi Vigyan Kendra (KVK) / agriculture
officer, since they depend on crop, soil and region.
"""

# ---------------------------------------------------------------------------
# Species database for the 9 weed classes the model can predict.
# ---------------------------------------------------------------------------
WEEDS = {
    "Black-grass": {
        "common_name": "Black-grass",
        "hindi_name": "— (no common Hindi name)",
        "scientific_name": "Alopecurus myosuroides",
        "risk": "High",
        "description": "Annual grass weed of cereal crops, especially wheat. It looks like a young cereal plant, produces many seeds, and is well known for developing resistance to herbicides when the same chemistry is used repeatedly.",
        "health_hazard": "No direct health hazard to people or livestock at normal field exposure; its main harm is heavy yield loss in cereals.",
        "precautions": [
            "Do not rely on one herbicide again and again; resistance builds up quickly in this weed.",
            "Clean seed drills, harvesters and machinery so its seeds do not spread to clean fields.",
            "Use clean, certified crop seed.",
        ],
        "control": [
            "Use a stale seedbed: let weed seeds germinate after shallow cultivation, then destroy the seedlings before sowing the crop.",
            "Delay sowing where the season allows, and use a competitive crop variety and correct seed rate.",
            "Rotate crops (for example with a broadleaf crop) so different control methods can be used.",
            "Use only herbicides locally recommended for your crop and region, strictly as per label and local advice.",
        ],
    },
    "Charlock": {
        "common_name": "Charlock (Wild Mustard)",
        "hindi_name": "जंगली सरसों (Jangli Sarson)",
        "scientific_name": "Sinapis arvensis",
        "risk": "Medium",
        "description": "Fast-growing annual broadleaf weed of the mustard family with bright yellow four-petalled flowers. It competes strongly with young crops and its seeds can stay alive in soil for many years.",
        "health_hazard": "Seeds are harmful to livestock if eaten in quantity; do not mix charlock seed with feed or food grain.",
        "precautions": [
            "Remove plants before flowering and seed set; one plant makes many long-lived seeds.",
            "Clean harvested grain and machinery so seeds do not spread.",
            "Do not feed seed-contaminated material to animals.",
        ],
        "control": [
            "Hand weeding or inter-row hoeing while plants are young, before flowering.",
            "Stale seedbed preparation before sowing to flush out and destroy seedlings.",
            "Crop rotation and a dense, competitive crop stand to shade it out.",
            "Broadleaf herbicides only where locally recommended for your crop, strictly as per label and local advice.",
        ],
    },
    "Cleavers": {
        "common_name": "Cleavers (Goosegrass / Stickyweed)",
        "hindi_name": "— (no common Hindi name)",
        "scientific_name": "Galium aparine",
        "risk": "Medium",
        "description": "Annual climbing weed with hooked hairs that stick to clothes, animals and crop plants. It scrambles over the crop, causes lodging (crop falling over) and makes harvesting difficult.",
        "health_hazard": "No serious health hazard; the sticky stems can irritate skin slightly and contaminate harvested produce with seeds.",
        "precautions": [
            "Wear gloves when pulling it out; the hooked hairs cling to skin and clothing.",
            "Remove it before its round seeds mature and drop.",
            "Clean machinery and clothing after working in infested patches so seeds do not travel.",
        ],
        "control": [
            "Hand-pull young plants before they climb into the crop canopy.",
            "Hoeing between rows in wide-spaced crops while plants are small.",
            "Crop rotation and competitive crop growth to suppress late seedlings.",
            "Herbicides only where locally recommended for your crop, strictly as per label and local advice.",
        ],
    },
    "Common Chickweed": {
        "common_name": "Common Chickweed",
        "hindi_name": "— (no common Hindi name)",
        "scientific_name": "Stellaria media",
        "risk": "Medium",
        "description": "Low, spreading annual weed with small oval leaves and tiny white star-shaped flowers. It grows fast in cool, moist conditions, forms a dense mat, and can flower and seed several times in a season.",
        "health_hazard": "Generally low hazard, but do not eat any wild plant based on an app prediction; similar-looking plants can be unsafe.",
        "precautions": [
            "Remove it before it forms a mat and sets seed; it seeds very quickly.",
            "Keep field edges and irrigation channels clean, as it spreads from there.",
            "Avoid moving soil from infested patches to clean areas.",
        ],
        "control": [
            "Hand weeding or shallow hoeing while plants are young; repeat if new seedlings appear.",
            "Mulching in vegetable and wide-row crops to block light.",
            "Stale seedbed preparation before sowing.",
            "Herbicides only where locally recommended for your crop, strictly as per label and local advice.",
        ],
    },
    "Fat Hen": {
        "common_name": "Fat Hen (Lamb's Quarters)",
        "hindi_name": "बथुआ (Bathua)",
        "scientific_name": "Chenopodium album",
        "risk": "Medium",
        "description": "Upright annual broadleaf weed with mealy, grey-green, diamond-shaped leaves. It grows tall, shades young crops, and produces very large numbers of seeds that stay viable in soil for years.",
        "health_hazard": "Young leaves are eaten in some regions, but the plant can accumulate nitrates and oxalates; do not eat it based on an app prediction, and do not feed large amounts to livestock.",
        "precautions": [
            "Remove before seed set; seeds survive in soil for years.",
            "Do not compost mature, seed-bearing plants.",
            "Clean machinery after working in infested fields.",
        ],
        "control": [
            "Hand weeding or hoeing 25-35 days after sowing, before plants grow tall.",
            "Stale seedbed preparation and crop rotation to reduce the seed bank.",
            "Mulching and a competitive crop stand to shade seedlings.",
            "Broadleaf herbicides only where locally recommended for your crop, strictly as per label and local advice.",
        ],
    },
    "Loose Silky-bent": {
        "common_name": "Loose Silky-bent",
        "hindi_name": "— (no common Hindi name)",
        "scientific_name": "Apera spica-venti",
        "risk": "High",
        "description": "Annual grass weed of cereal crops with a loose, silky, spreading flower head. Like black-grass, it is hard to tell apart from young cereals and can build up quickly if it is allowed to seed.",
        "health_hazard": "No direct health hazard to people or livestock at normal field exposure; its main harm is yield loss in cereals.",
        "precautions": [
            "Do not let it seed; a few plants this year become a patch next year.",
            "Clean seed drills and harvesters between fields.",
            "Use clean, certified crop seed.",
        ],
        "control": [
            "Stale seedbed: encourage germination with shallow cultivation, then destroy seedlings before sowing.",
            "Delayed sowing where the season allows, plus a competitive crop variety and correct seed rate.",
            "Rotate with broadleaf crops so different control methods can be used.",
            "Grass-weed herbicides only where locally recommended for your crop and region, strictly as per label and local advice.",
        ],
    },
    "Scentless Mayweed": {
        "common_name": "Scentless Mayweed",
        "hindi_name": "— (no common Hindi name)",
        "scientific_name": "Tripleurospermum inodorum",
        "risk": "Medium",
        "description": "Annual broadleaf weed with finely divided, feathery leaves and white daisy-like flowers with a yellow centre. It has little smell when crushed, unlike similar mayweeds, and produces many seeds.",
        "health_hazard": "Generally low hazard; handling large amounts may irritate sensitive skin, so wear gloves when pulling it.",
        "precautions": [
            "Remove before flowering and seed set.",
            "Do not compost mature, seed-bearing plants.",
            "Keep field margins clean so it does not spread into the crop.",
        ],
        "control": [
            "Hand weeding or hoeing while plants are young.",
            "Stale seedbed preparation before sowing.",
            "Crop rotation and a dense crop stand to compete with seedlings.",
            "Broadleaf herbicides only where locally recommended for your crop, strictly as per label and local advice.",
        ],
    },
    "Shepherd’s Purse": {
        "common_name": "Shepherd's Purse",
        "hindi_name": "— (no common Hindi name)",
        "scientific_name": "Capsella bursa-pastoris",
        "risk": "Low",
        "description": "Small annual broadleaf weed, easily recognised by its heart-shaped seed pods. It grows in a flat rosette first, then sends up a thin flowering stem, and can complete its life cycle quickly.",
        "health_hazard": "Generally low hazard, but do not eat any wild plant based on an app prediction.",
        "precautions": [
            "Remove before the heart-shaped pods ripen and shed seed.",
            "Keep paths, field edges and channels clean; it spreads from disturbed ground.",
        ],
        "control": [
            "Hand weeding or shallow hoeing; it is easy to pull while young.",
            "Mulching in vegetable and wide-row crops.",
            "Stale seedbed preparation before sowing.",
            "Herbicides are rarely needed for this weed alone; if used, only as locally recommended for your crop and per label advice.",
        ],
    },
    "Small-flowered Cranesbill": {
        "common_name": "Small-flowered Cranesbill",
        "hindi_name": "— (no common Hindi name)",
        "scientific_name": "Geranium pusillum",
        "risk": "Low",
        "description": "Low, spreading annual weed with rounded, lobed leaves and very small pink-purple flowers. It forms a ground-hugging mat and is mostly a problem in open, wide-spaced crops.",
        "health_hazard": "Generally low hazard to people and livestock at normal field exposure.",
        "precautions": [
            "Remove before seed set; its seeds are flicked out of the ripe pods.",
            "Avoid moving soil from infested patches to clean areas.",
        ],
        "control": [
            "Hand weeding or hoeing while plants are young.",
            "Mulching to block light in wide-row and vegetable crops.",
            "A competitive, quickly closing crop canopy to shade it out.",
            "Herbicides only where locally recommended for your crop, strictly as per label and local advice.",
        ],
    },
}

# ---------------------------------------------------------------------------
# Generic info used when a predicted weed has no detailed entry above.
# ---------------------------------------------------------------------------
GENERIC_WEED = {
    "title": "Weed detected (species not identified)",
    "note": "General advice for the identified weed.",
    "precautions": [
        "Remove weeds early (first 3-4 weeks) - this is when they hurt yield the most.",
        "Remove before flowering/seed set to stop them spreading.",
        "Wear gloves; some weeds cause skin allergies or are toxic.",
        "Clean tools and machinery after working in weedy patches.",
        "Do not compost weeds that already carry seeds or tubers.",
    ],
    "control": [
        "Manual: hand weeding or hoeing between rows.",
        "Cultural: crop rotation, correct seed rate and spacing, mulching.",
        "Chemical (last resort): use only the herbicide recommended for your crop and weed type.",
    ],
}

GENERIC_CROP = {
    "title": "Crop detected",
    "precautions": [
        "Do not spray non-selective herbicide near this plant.",
        "Keep the area around crop plants free of weeds in the early growth stage.",
    ],
}

HERBICIDE_SAFETY = [
    "Read the label fully; use the exact dose and the crop stage mentioned on it.",
    "Wear gloves, mask, goggles and full-cover clothing while spraying.",
    "Spray in calm weather (no strong wind, no rain expected within hours).",
    "Keep away from water sources, children and animals; store in original containers.",
    "Wash hands/clothes after spraying and never eat or smoke while spraying.",
]

DISCLAIMER = (
    "Advice is general guidance. Confirm herbicide choice, dose and timing with your "
    "local Krishi Vigyan Kendra (KVK) or agriculture officer."
)
