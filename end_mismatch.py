import RNA
seq_a = 'CCACGTCGATTAGCTAGCAT'
end_mismatch_b = 'ATGCTAGCTAATCGACGTGC'
structure, mfe = RNA.cofold(seq_a + '&' + end_mismatch_b)
print(structure)
print(mfe)