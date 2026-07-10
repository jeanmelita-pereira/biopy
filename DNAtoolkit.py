#validate a sequence
Nucleotides=['A','T','G','C']
def validateseq(seq):
    for i in seq.upper():
        if i not in Nucleotides:
            return False
            break
    return seq.upper()

#counting nucleotide fxn
def CountNuc(seq):
    data={'A':0, 'T':0, 'G':0, 'C':0}
    for i in seq.upper():
        data[i]+=1
    return data
    '''return dict(collections.Counter(seq)) afrer importing collections and with this you can skip all the 4 lines into this 1 single line'''

#transcription of Dna
def Transcription(seq):
    return seq.upper().replace("T","U")

#reverse complement of dna
def ReverseComp(seq):
    rev=seq[::-1].upper()
    complement={
        'A':'T', 'T':'A', 'G':'C', 'C':'G'
    }
    revcomp=""
    for i in rev:
        revcomp+=complement[i]
    return revcomp