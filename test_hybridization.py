import RNA
def test_perfect_match_binds_fully():
    seq_a = 'CCACGTCGATTAGCTAGCAT'
    seq_b = 'ATGCTAGCTAATCGACGTGG'
    structure, mfe = RNA.cofold(seq_a + '&' + seq_b)
    assert '.' not in structure
    assert mfe < -30
def test_internal_mismatch_weakens_binding():
    seq_a = 'CCACGTCGATTAGCTAGCAT'
    mismatch_b = 'ATGCTAGCTAATCGACCTGG'
    _, mfe = RNA.cofold(seq_a + '&' + mismatch_b)
    assert -35 < mfe < -25
def test_end_mismatch_weaker_than_internal():
    seq_a = 'CCACGTCGATTAGCTAGCAT'
    end_mismatch_b = 'ATGCTAGCTAATCGACGTGC'
    internal_mismatch_b = 'ATGCTAGCTAATCGACCTGG'
    _, end_mfe = RNA.cofold(seq_a + '&' + end_mismatch_b)
    _, internal_mfe = RNA.cofold(seq_a + '&' + internal_mismatch_b)
    assert end_mfe < internal_mfe
def test_strand_a_has_no_self_structure():
    seq_a = 'CCACGTCGATTAGCTAGCAT'
    structure, _ = RNA.fold(seq_a)
    assert '(' not in structure