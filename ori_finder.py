# 1. Bring in the two counting functions we just checked.
from algorithms import count_kmer, find_most_frequent_kmers

# Bring in the FASTA reader we wrote in Part 2.
from helpers import read_fasta

# 2. Open the 799-letter sample we saved in Part 2.
sample_path = "samples/NC_000868.1_known_ori_799.fasta"
sample_name, sample_dna = read_fasta(sample_path)
print("Sample:", sample_name)
print("Letters in the sample:", len(sample_dna))

# 3. Count every 13-letter subsequence in the sample.
pattern_length = 13
patterns, highest = find_most_frequent_kmers(sample_dna, pattern_length)
print("Patterns tied for the highest count:", len(patterns))
print("Highest count:", highest)

# 4. Check the eight different mini-ORB patterns from Figure 2A.
published_patterns = [
    "ATTTCCACTGGAG",
    "ATTTCCAGTGGAA",
    "GTTTCCACTGGAA",
    "ATTTCCACAGGAA",
    "ATTTCCGATGGAA",
    "ATTTCCACTGGAA",
    "GGTTCCAGTGGAA",
    "AGTTCCACTGGAA",
]
for pattern in published_patterns:
    matches = count_kmer(sample_dna, pattern)
    print(pattern, matches)
