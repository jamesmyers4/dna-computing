import RNA
seq_a = 'CCACGTCGATTAGCTAGCAT'
mismatch_b = 'ATGCTAGCTAATCGACCTGG'
structure, mfe = RNA.cofold(seq_a + '&' + mismatch_b)
print(structure)
print(mfe)
