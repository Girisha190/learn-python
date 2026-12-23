#count number of vowels and consonents in wordd
word=input("Enter a word :")
vowels=0
cons=0
for char in word.replace(" ","").lower():
    if char.isalpha():
        if char in "aeiou":
            vowels+=1
        else:
            cons+=1
    else:
        continue
print("Number of vowels :",vowels)
print("Number of consonents:",cons)