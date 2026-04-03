import pandas as pd

def hex_to_rgba(hex_color, opacity: float) -> str:
    # check for nan values
    if pd.isna(hex_color) or not isinstance(hex_color, str):
        pass
    else:
        r, g, b = (int(hex_color.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
        return f"rgba({r},{g},{b},{opacity})"