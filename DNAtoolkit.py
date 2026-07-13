#validate a sequence
from structures import *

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

def TranslateSeq(seq,init_pos=0):
    protein_seq=[]

    for pos in range(init_pos,len(seq)-2,3):
        codon=seq[pos:pos+3].upper()#prepare codons
        aminoacid=DNA_Codons[codon] #belongs to structures module,u obtain amino acid for the particular codon
        protein_seq.append(aminoacid) #append it in list
    return protein_seq

def CodonFreQOfSeq(seq,init_pos=0):
    freq={}
    for pos in range(init_pos,len(seq)-2,3):
        codon=seq[pos:pos+3].upper()
        if codon  in freq:
            freq[codon]+=1
        else:
            freq[codon]=1
    return freq

def SpecificCodonFreq(seq,a):
    codons=[]
    for i in range(0,len(seq)-2,3):
        codon=seq[i:i+3].upper()
        codons.append(codon)
    target_codons=[]
    for i in codons:
        if DNA_Codons.get(i)==a:
            target_codons.append(i)
        if not target_codons:
            return {}
    counts=Counter(target_codons)#creates a dict and stores the counts of the codon as values
    total=sum(counts.values())

#find the reading frames
frames=[]
def orfind(seq):
    frames.append(TranslateSeq(seq,0))
    frames.append(TranslateSeq(seq,1))
    frames.append(TranslateSeq(seq,2))
    frames.append(TranslateSeq(ReverseComp(seq),0))
    frames.append(TranslateSeq(ReverseComp(seq),1))
    frames.append(TranslateSeq(ReverseComp(seq),2))
    return frames

                


        