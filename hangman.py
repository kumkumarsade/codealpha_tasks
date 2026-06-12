import random
words =["python","school","computer","coding","apple"]
word = random.choice(words)
guessed_word =["_"]*len (word)
attempts = 6
while attempts > 0 and "_" in guessed_word:
 print ("Word:",""   .join (guessed_word))
 print ("attempts left :",attempts)
 guess = input ("Enter a letter: ").lower()
 if guess in word:      
      for i in range (len(word)):
                 if word [i]==guess:
                     guessed_word [i] = guess
 else:
         attempts =1
         print ("Wrong guess!")
             
             


     
           