#def greet(name):
    #print(f"Hello, {name}")

#greet("Alice")

#def gc_content(gc,length):
  #  return (gc / length) * 100

#result = gc_content(4, 6)
#print(result)
#with open("sequence.txt", "r") as file:
   # sequence = file.read()
#print(sequence) 
sequence= "ATGCGATCGC"
#sequence = input("Enter a DNA sequence: ").upper()
print("Sequence:", sequence)
print("Length:", len(sequence))
print("A:", sequence.count("A"))
print("T:", sequence.count("T"))
print("G:", sequence.count("G"))
print("C:", sequence.count("C"))
gc_count = sequence.count("G") + sequence.count("C")
gc_content = (gc_count / len(sequence)) * 100
print("GC Content:", round(gc_content, 2),"%")