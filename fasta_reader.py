#Clean and split file first

class FastaReader:
    def __init__(self, filename):
        with open(filename, "r", encoding="utf-8") as f:
             self.sequence = f.read()
             

    def clean_dict(self):
        cleaned = {}
        current_id = None
        lines = self.sequence.splitlines()
            
        for line in lines:
            
            if line.startswith(">"):
                current_id = line
                cleaned[current_id] = ""

            else:
                if current_id is None:
                    continue
                cleaned[current_id] += line.strip().upper()
      
        return cleaned
    

if __name__ == "__main__":
    f = FastaReader("Examples/Seq1.fasta")
    result = f.clean_dict()
    print(result)
