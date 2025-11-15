def censor(text,word):
  
  if word in text:
    word_len = len(word)
    text = text.replace(word, "*" * word_len)
  return text



print(censor("Hello I am good","am"))