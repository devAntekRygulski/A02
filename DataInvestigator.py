class DataInvestigator:
    def __init__(self, df):
        try:
            self.df = df
            self.error = False
        except Exception:
            self.error = True

    def baseline(self, col):
        try:
            if self.error:
                return None
            col_name = self.df.columns[col]
            return self.df[col_name].mode()[0]
        except Exception:
            return None

    def corr(self, col1, col2):
        try:
            if self.error:
                return None
            col1 = self.df.columns[col1]
            col2 = self.df.columns[col2]
            return self.df[col1].corr(self.df[col2])
        except Exception:
            return None

    def zeroR(self, col):
        # As I understand it, this is same as baseline
        try:
            if self.error:
                return None
            col_name = self.df.columns[col]
            return self.df[col_name].mode()[0]
        except Exception:
            return None
