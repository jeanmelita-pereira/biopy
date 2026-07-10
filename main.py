import random
from random import choice

from DNAtoolkit import *
dna="atgcg"
c=validateseq(dna)
print(c)

#generate random sequences using random
n=3
sequence=''.join([random.choice(Nucleotides) for i in range(n)])
print(sequence)

#nucleotidecount
count=CountNuc(dna)
print(count)

#transcrition
rna=Transcription(dna)
print(rna)

#revcomp
r=ReverseComp(dna)
print(r)
