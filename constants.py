import numpy as np


class Config:
    DESIRED_COLS = [
        "package_ndc",
        "generic_name",
        "therapeutic_category",
        "dosage_form",
        "company_name",
        "status",
        "openfda_route",
        "availability",
        "shortage_reason",
    ]

    OUTPUT_COLS = [
        "package_ndc",
        "generic_name",
        "therapeutic_category",
        "dosage_form",
        "company_name",
        "availability",
        "shortage_reason",
    ]

    TYPOS = {
        "Limited Availabiltiy": "Limited Availability",
        "Limited Availablity": "Limited Availability",
        "Avaliable": "Available",
    }

    DRUG_DELIVERY_MAPPING = {
        "ORAL": "Oral",
        "INTRAVENOUS": "Injection",
        "INTRAMUSCULAR": "Injection",
        "SUBCUTANEOUS": "Injection",
        "INTRA-ARTICULAR": "Injection",
        "INTRA-ARTERIAL": "Injection",
        "INTRALESIONAL": "Injection",
        "EPIDURAL": "Injection",
        "SUBARACHNOID": "Injection",
        "PERINEURAL": "Injection",
        "RETROBULBAR": "Injection",
        "TRANSDERMAL": "Topical",
        "OPHTHALMIC": "Topical",
        "NASAL": "Topical",
        "RESPIRATORY (INHALATION)": "Inhalation",
        "ENDOTRACHEAL": "Inhalation",
        "INFILTRATION": "Topical",
        "IRRIGATION": "Irrigation",
        np.nan: "Unknown",
    }

    THERAPEUTIC_PARENT_MAPPING = {
        "Analgesia/Addiction": "Pain & CNS",
        "Anesthesia": "Pain & CNS",
        "Cardiovascular": "Cardio/Metabolic",
        "Rheumatology": "Rheumatology",
        "Oncology": "Oncology",
        "Endocrinology/Metabolism": "Cardio/Metabolic",
        "Psychiatry": "Pain & CNS",
        "Gastroenterology": "Gastroenterology",
        "Neurology": "Pain & CNS",
        "Anti-Infective": "Anti-Infective",
        "Other": "Other",
        "Hematology": "Hematology",
        "Pulmonary/Allergy": "Pulmonary/Allergy",
        "Dermatology": "Dermatology",
        "Antiviral": "Antiviral",
        "Medical Imaging": "Medical Imaging",
        "Total Parenteral Nutrition": "Total Parenteral Nutrition",
        "Ophthalmology": "Ophthalmology",
        "Pediatric": "Pediatric",
    }

    # CHART OUTPUT

    # fonts
    FONT_FAMILY = "Chivo"

    # colors for output
    BLACK = "#1c2924"
    TRANSPARENT = "rgba(0,0,0,0)"
    CHART_LINE = "#B0C2BB"
    GREEN = "#99E7BB"
    YELLOW = "#D3FF83"
    DARK_GREEN = "#16967A"
    DARK_BLUE = "#418EA1"
    WHITE = "#FFFFFF"
    BLUE = "#98DCCD"
    PINK = "#EBA2BD"
    GREY = "#D7D7D7"
    RED = "#AA3B64"
    BROWN = "#A28D77"

    PALETTE = [PINK, BLUE, YELLOW, DARK_GREEN, RED, GREEN, DARK_BLUE, GREY, BROWN]
    PALETTE2 = [YELLOW, DARK_GREEN, RED, GREEN, DARK_BLUE, GREY, BROWN]

    THERAPEUTIC_COLOR_MAPPING = {
        "Pain & CNS": BLUE,
        "Cardio/Metabolic": PINK
    }

    CHART_LAYOUT = {
        "paper_bgcolor": TRANSPARENT,
        "plot_bgcolor": TRANSPARENT,
        "font_family": FONT_FAMILY,
        "font_color": BLACK,
        "xaxis": {
            "linecolor": CHART_LINE,
            "gridcolor": TRANSPARENT,
            "zerolinecolor": CHART_LINE,
        },
        "yaxis": {
            "linecolor": CHART_LINE,
            "gridcolor": TRANSPARENT,
            "zerolinecolor": CHART_LINE,
        },
        "legend": {
            "orientation": "h",
            "yanchor": "top",
        },
        "margin": {"l": 50, "r": 50, "t": 50, "b": 50},
    }

    CHART_CONFIG = {"displayModeBar": False}
