
from fasta_reader import FastaReader

class Stats:
    def __init__(self, header, sequence):
        self.header = header
        self.sequence = sequence.upper()

    def length(self):
        return len(self.sequence)
        

    def count_nucleotides(self):
        nucleotides = {}
        nucleotides["A"] = self.sequence.count("A")
        nucleotides["C"] = self.sequence.count("C")
        nucleotides["G"] = self.sequence.count("G")       
        nucleotides["T"] = self.sequence.count("T")
        return nucleotides
    
    def gc_content(self):
        if len(self.sequence) == 0:
            return 0.0
        return round((self.sequence.count("G") + self.sequence.count("C"))/len(self.sequence)*100, 3)
    
    def count_unknown_bases(self):
        count = 0
        for letter in self.sequence:
            if letter not in "ATCG":
                count += 1

        return count
            
            
if __name__ == "__main__":
    seqs = FastaReader("Examples/Seq_dna.fasta").clean_dict()
    for header, seq in seqs.items():
        info = Stats(header, seq)
        print(header.lstrip(">"))
        print("Length:", info.length())
        print("Nucleotides:", info.count_nucleotides())
        print("GC content (%):", info.gc_content())
        print("Unknown bases:", info.count_unknown_bases())
        print()

