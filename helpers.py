def read_fasta(filename):
    """Read one DNA sequence from a FASTA file."""
    # 1. Open the file as text using UTF-8.
    with open(filename, encoding="utf-8") as fasta_file:
        # 2. Read the label and check that it starts with >.
        # Read that first line before we start collecting DNA.
        header = fasta_file.readline().strip()
        if not header.startswith(">"):
            raise ValueError("FASTA needs a description line.")

        # 3. Read the DNA one line at a time.
        # strip() removes spaces at the ends and the line break.
        dna_lines = []
        for line in fasta_file:
            dna_lines.append(line.strip())

    # 4. Join the lines so Python can work with one long sequence.
    # Use uppercase letters so we can check them against A, C, G and T.
    dna = "".join(dna_lines).upper()
    if not dna or any(letter not in "ACGT" for letter in dna):
        raise ValueError("Expected DNA made from A, C, G and T.")

    # 5. Give back the label without > and the sequence separately.
    return header[1:], dna


def write_fasta(filename, label, dna):
    # 1. Open the new FASTA file so we can write to it.
    with open(filename, "w", encoding="utf-8") as fasta_file:
        # 2. Write the label on the first line.
        fasta_file.write(">" + label + "\n")

        # 3. Write 60 DNA letters per line.
        for start in range(0, len(dna), 60):
            fasta_file.write(dna[start : start + 60] + "\n")
