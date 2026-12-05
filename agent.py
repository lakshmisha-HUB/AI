
# agent.py

from knowledge_base import WASTE_KNOWLEDGE


def intelligent_agent(
    item_name,
    material,
    condition,
    has_battery,
    chemical_or_toxic,
    sharp_or_broken
):

    item = item_name.lower().strip()

    # Initialise category scores
    scores = {
        category: 0
        for category in WASTE_KNOWLEDGE
    }

    reasons = []

    # STEP 1: Analyse item name
    for category, details in WASTE_KNOWLEDGE.items():

        for keyword in details["examples"]:

            if keyword in item:

                scores[category] += 5

                reasons.append(
                    f"Item description matched '{keyword}'."
                )

    # STEP 2: Analyse material
    material_rules = {
        "Organic / food": "Biodegradable",
        "Paper / cardboard": "Recyclable",
        "Plastic": "Recyclable",
        "Glass": "Recyclable",
        "Metal": "Recyclable",
        "Electronic": "E-Waste",
        "Chemical": "Hazardous",
        "Mixed / unknown": "General"
    }

    material_category = material_rules[material]

    scores[material_category] += 3

    reasons.append(
        f"Material selected: {material}."
    )

    # STEP 3: Analyse condition
    if condition == "Clean and dry":

        if material in [
            "Paper / cardboard",
            "Plastic",
            "Glass",
            "Metal"
        ]:

            scores["Recyclable"] += 2

            reasons.append(
                "Clean and dry condition supports recycling."
            )

    elif condition == "Dirty / food-contaminated":

        if material in [
            "Paper / cardboard",
            "Plastic"
        ]:

            scores["General"] += 2

            reasons.append(
                "Contamination may reduce recyclability."
            )

    elif condition == "Broken":

        scores["General"] += 1

        reasons.append(
            "Broken condition requires careful handling."
        )

    # STEP 4: Safety checks
    if has_battery:

        scores["E-Waste"] += 10

        reasons.append(
            "Battery detected: e-waste handling is required."
        )

    if chemical_or_toxic:

        scores["Hazardous"] += 12

        reasons.append(
            "Chemical or toxic property detected."
        )

    if sharp_or_broken:

        scores["Hazardous"] += 4

        reasons.append(
            "Sharp or broken item requires safe handling."
        )

    # STEP 5: Make intelligent decision
    category = max(
        scores,
        key=scores.get
    )

    total_score = sum(scores.values())

    confidence = (
        round(scores[category] / total_score * 100)
        if total_score > 0 else 0
    )

    # Safety priority rules
    if chemical_or_toxic:

        category = "Hazardous"
        confidence = max(confidence, 85)

    elif has_battery:

        category = "E-Waste"
        confidence = max(confidence, 80)

    # Avoid misleading confidence for vague input
    if len(item) < 3:
        confidence = min(confidence, 45)

    return {
        "category": category,
        "confidence": confidence,
        "reasons": reasons,
        "scores": scores,
        "recommendation": (
            WASTE_KNOWLEDGE[category]["recommendation"]
        ),
        "description": (
            WASTE_KNOWLEDGE[category]["description"]
        )
    }
