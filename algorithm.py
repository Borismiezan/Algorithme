def analyze_sentence(sentence):
    """
    Analyzes a sentence character by character to determine:
    1. Length of the sentence.
    2. Number of words (assuming separated by single space).
    3. Number of vowels.
    """
    
    # Initialize counters
    length_counter = 0
    word_counter = 0
    vowel_counter = 0
    
    vowels = "aeiouyAEIOUY"
    
    # We need to simulate reading character by character until the point.
    # In a real stream we would break on '.', but here we iterate the string.
    
    # Pre-check: if empty or just dot, handle gracefully.
    # But usually we assume valid input ending with dot.
    
    # Assuming at least one word if there are characters other than dot.
    # Strategy: Start word_counter at 0. If we encounter a character that is not a space
    # and we are not currently in a word, we could count. 
    # BUT, instructions say "assuming words are separated by a single space".
    # Simplified logic: word_count = space_count + 1 (if length > 1).
    
    # Let's verify the "start at 1" logic.
    if len(sentence) > 1:
        word_counter = 1
    else:
        # Just a dot or empty
        word_counter = 0

    print("Reading sentence character by character:")
    
    for char in sentence:
        length_counter += 1
        
        # Check for Check vowel
        if char in vowels:
            vowel_counter += 1
            
        # Check for space to count words
        if char == ' ':
            word_counter += 1
            
        # Check for point to stop (though the loop handles it normally, 
        # the instructions imply we stop processing at the point).
        # "Le dernier caractère est le point." -> implicitly it's part of the sentence length.
        if char == '.':
            break
            
    return length_counter, word_counter, vowel_counter

# Test the algorithm
sentence = "Bienvenue chez Gomycode."
length, words, vowels = analyze_sentence(sentence)

print("-" * 20)
print(f"Sentence: {sentence}")
print(f"Length: {length}")
print(f"Words: {words}")
print(f"Vowels: {vowels}")
