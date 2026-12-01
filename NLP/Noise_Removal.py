import re   
text="""i love # python and# nlp! 
Visit https://www.example.com 
This is an email:test@example.com 
Python is very usefull @college."""

print("Original text:")
print(text)

text=re.sub(r'[@!#]\W+',' ',text)                # Hashtag    
text=re.sub(r'https?://\S+|www\.\S+'," ",text)  #Url
text=re.sub(r'\S+@\S+'," ",text)                 #mail
text=re.sub(r'@\w+'," ",text)
text=re.sub(r'\s+',' ',text).strip()                #extra space

print("Cleaned text:")
print(text)