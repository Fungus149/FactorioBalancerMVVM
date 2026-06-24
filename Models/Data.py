import pandas as pd
from dataclasses import dataclass

@dataclass
class ModData:
    df: pd.DataFrame
    mod: str