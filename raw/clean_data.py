import pandas as pd

from constants import Config


class DataCleaner:
    def __init__(self, data: pd.DataFrame):
        self.df = data

    def clean_data(self):
        """
        Runs the full preprocessing pipeline:
        - Selects desired columns
        - Filters current/resolved drugs
        - Flattens list fields
        - Cleans typos in availability field
        - Drops duplicate values
        - Assigns count of 1 to each entry
        """
        self.df = self.df[Config.DESIRED_COLS]
        self._select_current_drugs()
        self._select_first_entry()
        self._clean_availability_typos()
        self.df = self.df.drop_duplicates()
        self.df["count"] = 1
        return self.df

    def _select_current_drugs(self):
        """In this analysis we only use drugs with status of Current or Resolved, excluding drugs that are
        To be Discontinued."""
        df = self.df[self.df["status"] != "To Be Discontinued"].copy()
        # assume drugs marked as resolved are now available
        df.loc[df["status"] == "Resolved", "availability"] = "Available"
        self.df = df

    def _select_first_entry(self):
        """Some data is returned as a list. We assume the first entry is the most relevant."""
        cols_returned_as_list = [
            col for col in self.df.columns if col.startswith("openfda_")
        ]
        # therapeutic category is also a list
        cols_returned_as_list += ["therapeutic_category"]
        for col in cols_returned_as_list:
            self.df[col] = self.df[col].str[0]

    def _clean_availability_typos(self):
        """Removes typos in the availability field."""
        for typo in Config.TYPOS:
            self.df["availability"] = self.df["availability"].str.replace(
                typo, "Limited Availability"
            )
