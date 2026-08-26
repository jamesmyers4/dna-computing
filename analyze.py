import RNA
seq_a = 'CCACGTCGATTAGCTAGCAT'
seq_b = 'ATGCTAGCTAATCGACGTGG'
structure, mfe = RNA.cofold(seq_a + '&' + seq_b)
print(structure)
print(mfe)
