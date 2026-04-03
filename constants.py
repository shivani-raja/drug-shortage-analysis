import numpy as np


class Config:
    DESIRED_COLS = [
        "discontinued_date",
        "initial_posting_date",
        "package_ndc",
        "generic_name",
        "update_date",
        "therapeutic_category",
        "dosage_form",
        "company_name",
        "status",
        "openfda_generic_name",
        "openfda_product_type",
        "openfda_route",
        "availability",
        "shortage_reason",
        "openfda_pharm_class_epc",
    ]

    TYPOS = ["Limited Availabiltiy", "Limited Availablity"]

    DRUG_DELIVERY_MAPPING = {
        "ORAL": "Oral",
        "INTRAVENOUS": "Injection/Parenteral",
        "INTRAMUSCULAR": "Injection/Parenteral",
        "SUBCUTANEOUS": "Injection/Parenteral",
        "INTRA-ARTICULAR": "Injection/Parenteral",
        "INTRA-ARTERIAL": "Injection/Parenteral",
        "INTRALESIONAL": "Injection/Parenteral",
        "EPIDURAL": "Injection/Parenteral",
        "SUBARACHNOID": "Injection/Parenteral",
        "PERINEURAL": "Injection/Parenteral",
        "RETROBULBAR": "Injection/Parenteral",
        "TRANSDERMAL": "Topical/Local",
        "OPHTHALMIC": "Topical/Local",
        "NASAL": "Topical/Local",
        "RESPIRATORY (INHALATION)": "Respiratory/Inhalation",
        "ENDOTRACHEAL": "Respiratory/Inhalation",
        "INFILTRATION": "Topical/Local",
        "IRRIGATION": "Irrigation/Other",
        np.nan: "Unknown",
    }

    TEMPLATE = "ggplot2"
