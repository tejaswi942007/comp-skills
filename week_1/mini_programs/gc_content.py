print("Welcome to the GC content percentage calculator")
sequence = input("Please type or copy/paste your sequence you would like me to analyze: ")

gc_count = sequence.count("G") + sequence.count("C")
gc_percentage = print(str((gc_count/len(sequence))*100) + "%")