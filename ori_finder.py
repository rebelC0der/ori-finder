# 1. Bring in Path and our FASTA reader.
from pathlib import Path

from helpers import read_fasta, write_fasta

# 2. Read the complete chromosome from the samples folder.
genome_path = Path("samples/NC_000868.1.fasta")
genome_name, genome = read_fasta(genome_path)

# 3. Check that we opened the chromosome we expected.
if "NC_000868.1" not in genome_name or len(genome) != 1_765_118:
    raise ValueError("Please check the complete NC_000868.1 FASTA file.")

# 4. Show the label, total length, and first 60 DNA letters.
print("Reference:", genome_name)
print("Chromosome bases:", len(genome))
print("First 60 DNA letters:", genome[:60])

# 1. Keep the DoriC positions for P. abyssi, then take those letters.
p_abyssi_ori_start = 122_701
p_abyssi_ori_end = 123_499
p_abyssi_ori_region = genome[p_abyssi_ori_start - 1 : p_abyssi_ori_end]

# 2. Give the sample its own file and label, then save it.
sample_path = Path("samples/NC_000868.1_known_ori_799.fasta")
sample_label = "P_abyssi_GE5_NC_000868.1_known_ori_region_799bp"
write_fasta(sample_path, sample_label, p_abyssi_ori_region)

# 3. Read the new file and check it against our sample.
sample_name, sample_dna = read_fasta(sample_path)
if len(sample_dna) != 799 or sample_dna != p_abyssi_ori_region:
    raise ValueError("The saved sample does not match our known region.")

# 4. Show the label, length, and first 60 letters of the sample.
print("Known sample:", sample_name)
print("Known-region bases:", len(sample_dna))
print("First 60 sample letters:", sample_dna[:60])
