def analyse_dna(sequence):

    def gc_content():
        gc_count = sequence.count('G') + sequence.count('C')

        return (gc_count / len(sequence)) * 100

    gc_percent = gc_content()
    if gc_percent > 50:
        print("The given DNA is GC rich.")
    elif gc_percent < 50:
        print("The given DNA is AT rich.")
    else:
        print("The given DNA has equal GC and AT content.")


seq=input("Enter the DNA sequence: ")
analyse_dna(seq)
