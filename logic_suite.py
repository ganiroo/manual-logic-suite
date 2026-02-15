# === TASK 1: Password Strength Evaluator ===
is_uppercase = False
is_lowercase = False
is_special_character = False
is_digit = False
password = input("Enter Password:")
all_digits = "0123456789"
all_lowercase = "abcdefghijklmnopqrstuvwxyz"
all_uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
digit_count = 0
lowercase_count = 0
uppercase_count = 0
special_count = 0

for char in password:
# iterate over each character to categorize as digit, lowercase, uppercase, or special
    if char in all_digits:
        digit_count +=1
        is_digit = True
    elif char in all_lowercase:
        is_lowercase = True
        lowercase_count += 1
    elif char in all_uppercase:
        is_uppercase = True
        uppercase_count += 1    
    else:
        special_count +=1
        is_special_character = True

check_types = is_uppercase + is_lowercase + is_special_character + is_digit
# counts how many character types are present (True=1, False=0)

if len(password)<6 or check_types == 1:
    strength = "Very Weak Password"
elif 6<=len(password)<=8 and check_types <= 2:
    strength = "Weak Password"
elif 8<=len(password)<=12 and check_types >= 3:
    strength = "Medium Password"
elif len(password)>12 and check_types == 4:
    strength = "Strong Password"    
else:
     strength ='Unevaluated'
    
print(f"password length: {len(password)}")
print(f"number of lowercase letters: {lowercase_count}")
print(f"number of uppercase letters: {uppercase_count}")
print(f"number of special characters: {special_count}")
print(f"number of digits: {digit_count}")
print(strength)
    
# === TASK 2: Text Normalizer ===

user_input = input("Enter your paragraph:").strip()
lower_string= user_input.lower()
final_string = ""
is_space = False

for char in lower_string:
    if char in [",",";","?","!"]:
#Check for special characters (",",";","?","!").
        char = " "
#Adds a space instead of these characters.
    if char != " ":
#Check to find non-space characters in the string.
        final_string += char
        is_space = False
    else:
        if not is_space:
#Adds space characters to the final string if the previous character isn't also space.
#This compress sequences of multiple consecutive spaces into a single space character.
            final_string += char
            is_space = True
                
print(final_string)

# === TASK 3: Text Statistics Suite ===

string = input("Please enter a sentence:").strip().lower()
splitted_string = string.split()
character_count = 0
vowel_count= 0
consonant_count= 0
short_words = []
long_words = []
lengths = []
distinct_lengths = []
max_counter= 0
most_frequent_length = 0

for char in string:
#counts non_space characters 
    if char in "aieou":
        vowel_count +=1
    elif char in "bcdfghjklmnprstvyz":
        consonant_count +=1
    if char != " ":
        character_count += 1


for word in splitted_string:
#counts word length but ignores non alphabetic characters
    word_length = 0
    for char in word:
        if char in "abcdefghijklmnopqrstuvwxyz":
            word_length += 1
        
    lengths.append(word_length)
 
    if word_length <= 3:
        short_words.append(word)
    elif word_length >= 7:
        long_words.append(word)
        
for length in lengths:
#Loop to find unique lengths. 
    if length not in distinct_lengths:
        distinct_lengths.append(length)


for unique_length in distinct_lengths:
    duplicate_counter = 0
    for length in lengths:
        if length == unique_length:
#checks how many of the same length is in the array.
            duplicate_counter += 1
            
    current_counter = duplicate_counter
      
    if max_counter<current_counter:
#this compares lengths until it finds a larger value for frequency and when it finds a larger value max value is set to the new max.
        max_counter = current_counter
        most_frequent_length = unique_length
       
print(f"Most frequent word length is: {most_frequent_length}. It appears {max_counter} times in your sentence. ")   
print(f"There are {len(short_words)} short words: {short_words}.")
print(f"There are {len(long_words)} long words: {long_words}.")
print(f"There are {vowel_count} vowels in your sentence.")
print(f"There are {consonant_count} consonants in your sentence.")
print(f"There are {character_count} non-space characters in your sentence.")

