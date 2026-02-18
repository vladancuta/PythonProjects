import fpdf
class PdfReport:
    """
    Create a pdf file that contains data about flatmates and bill split
    """
    def __init__(self, filename):
        self.filename = filename

    def generate(self, flatmate1, flatmate2, bill):
        # create a basic pdf file






