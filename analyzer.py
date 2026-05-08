def calc_gc(seq):
    """Calculate GC content of a sequence"""
    N=len(seq)
    Gcontent=seq.count("G")
    Ccontent=seq.count("C")
    plus=Gcontent+Ccontent
    total=plus/N
    return total
    
    
def dominant_nuc(seq):
   """Find the most dominant nucleotide"""
   A= seq.count("A")
   G= seq.count("G")
   T= seq.count("T")
   C=   seq.count("C")
   counts={ "A":A, "G":G, "T":T, "C":C}
   max_count= max(counts, key=counts.get) 
   return f" the most :- {max_count}"
   
   
def gc_level(seq):
    """Classify GC content level"""
    gc=calc_gc(seq)
    if gc > 0.5:
        print("level:- high")
    elif gc < 0.5:
        print("level:- low")
    else:
        print("level:- mid")


def analyze(seq):
    """Full sequence analysis"""
    print(f"sequence:- {seq}")
    print(f"length:- {len(seq)}")
    print(f"gc content:- {calc_gc(seq)}")
    gc_level(seq)
    print(dominant_nuc(seq))
seq="ATTGGCCATATCCGG" 
analyze(seq)

