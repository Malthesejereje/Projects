fasta_reader:
Reads FASTA files and returns a dictionary with the name of header as key, and the following sequence as the key-pair-value
FASTA-filer og returnerer fx header og sekvens).

Example using Seq1.fasta:
{'>seq1': 'ASTPGHTIIYEATSVCLHNDRTTIP',
'>seq2 #Other protein': 'ASQKRPSQRHGSKYLATASTMDHARHGFLPRHRDTGILDSIGRFFGGDRGAPKNMYKDSHHPARTAHYGSL
PQKSHGRTQDENPVVHFFKNIVTPRTPPPSQGKGRKSAHKGFKGVDAQGTLSKIFKLGGRDSRSGSPMARRELVISLIVES'}


stats.py:
Calculates basic statistics for each sequence in a DNA FASTA file, using the dictionary from fasta_reader.

Functions (in the Stats class):
- length(): number of characters in the sequence
- count_nucleotides(): dictionary with the count of A, C, G and T
- gc_content(): percentage of G and C (rounded to 3 decimals, 0.0 for empty sequences)
- count_unknown_bases(): number of characters that are not A, C, G or T (e.g. N)

Usage:
python stats.py

Example output using Seq_dna.fasta:
DNA seq 2
Length: 18
Nucleotides: {'A': 4, 'C': 4, 'G': 4, 'T': 4}
GC content (%): 44.444
Unknown bases: 2
