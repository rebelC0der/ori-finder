def count_kmer(sequence, kmer):
    # 1. Make sure we have a pattern and compare letters in uppercase.
    if not isinstance(kmer, str) or not kmer:
        raise ValueError("Please give us a pattern with at least one letter.")

    sequence = sequence.upper()
    kmer = kmer.upper()

    # 2. Look at every place where the pattern could fit.
    count = 0
    for start in range(len(sequence) - len(kmer) + 1):
        subsequence = sequence[start : start + len(kmer)]
        if subsequence == kmer:
            count += 1

    # 3. Give back the number of matches.
    return count

def find_most_frequent_kmers(sequence, k_len):
    # 1. Choose a length that fits the sequence.
    sequence = sequence.upper()
    if type(k_len) is not int or not 1 <= k_len <= len(sequence):
        raise ValueError("Choose a whole number from 1 to the sequence length.")

    # 2. Keep a count for every pattern we see.
    counts = {}
    for start in range(len(sequence) - k_len + 1):
        subsequence = sequence[start : start + k_len]
        counts[subsequence] = counts.get(subsequence, 0) + 1

    # 3. Keep every pattern with the highest count.
    highest = max(counts.values())
    winners = []
    for subsequence, count in counts.items():
        if count == highest:
            winners.append(subsequence)

    return winners, highest

def reverse_complement(sequence):
    # 1. Use the same letter case as our pairing table.
    sequence = sequence.upper()
    complements = {"A": "T", "T": "A", "C": "G", "G": "C"}

    # 2. Walk from the end and save each letter's partner.
    opposite = []
    for base in reversed(sequence):
        if base not in complements:
            raise ValueError("Use only A, C, G and T for this DNA sequence.")
        opposite.append(complements[base])

    # 3. Join the letters into one string.
    return "".join(opposite)
