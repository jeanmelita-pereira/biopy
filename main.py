import random
from random import choice

from DNAtoolkit import *
dna="atgcgcgtgcatgtgatgtag"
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

#translate to dna to protein
prot=TranslateSeq(dna,1)
print(prot)

#codon frequency
codonfreq=CodonFreQOfSeq(dna)
print(codonfreq)

#codonfreq of specific aminoacid
spefifreq=SpecificCodonFreq(dna,"_")
print(spefifreq)

#orf find 6 ,3 of forward and 3 of reverse strand
orf=orfind(dna)
print(orf)