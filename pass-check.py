import string
num = [0:10]
spec = [~,!,@,#,$,%,^,&,*,(,),_,+,=,{,},|,\,",:,?,>,<,,,.,/,',;]

password = input("Enter a password: ")
length = len(password) 
score = 0

#length check(s)
if 8 <= length:
  score += 2
if 5 < length < 8:
  score += 1

#character check(s)
for i in password: 
  if any string.punctuation in i:
    score += 1
  for g in num:
    if i == g:
      score += 1
   for f in spec:
     if i == f:
      score += 1


if score < 4:
  print("Weak")
elif 4 <= score <= 6:
  print("Medium")
else:
  print("Strong")
    


