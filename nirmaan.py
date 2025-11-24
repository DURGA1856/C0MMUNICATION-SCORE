import language_tool_python
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

tool =language_tool_python.LanguageTool('en-GB')
analyzer = SentimentIntensityAnalyzer()

def rubic_evulation(transcript,duration):
  text = transcript.strip()
  clean_text = text.split()
  word_count = len(clean_text)
  lower_text = [w.lower() for w in clean_text]

   # FOR SALULATION OR GREETINGS SCORE
  greetings1 = ["good morning","good night","good evening","good day","good to introduce me","good afternoon","hello everyone"]
  greetings2 = ["i am excited to introduce","i am very excited to introduce","feeling great","i am feeling great to introduce"]
  joined_text = " ".join(lower_text)
  salulation_score = 0

  if any(x in joined_text for x in greetings2):
    salulation_score = 5
  elif any(x in joined_text for x in greetings1):
    salulation_score = 4
  elif any(x in joined_text for x in ["hi","hello"]):
    salulation_score = 2
  else:
    salulation_score = 0

  print("SALULATION SCORE:",salulation_score)

 # key WORD PRESENCE

  must_haves = ["name","age","hobbies","class","family","school","interests"]
  word_presence_score = 0
  for x in must_haves:

    if x in lower_text:
      word_presence_score += 4
      if word_presence_score >= 20:
        break
     # WORDS PER MINUTE

  speech_score = 0
  minutes = float(duration)/(60) if duration > 0 else 0

  wpm = word_count/minutes if minutes > 0 else 0

  if wpm > 161:
    speech_score = 2
  elif wpm > 141 and wpm <= 161:
    speech_score = 6
  elif wpm > 111 and wpm <= 141:
    speech_score = 10
  elif wpm > 81 and wpm <= 111:
    speech_score = 6
  elif wpm <= 81 :
    speech_score = 2
  print("SPEECH SCORE :  ",speech_score)

   # FOR GRAMMAR CHECKING

  mistakes = tool.check(text)
  error_count_100 = len(mistakes)

  error_count= (error_count_100/word_count)*100
  grammar_metric = 1-min(error_count/10,1)
  grammar_score = 0
  if grammar_metric > 0.9:
    grammar_score = 10
  elif grammar_metric > 0.7:
    grammar_score = 8
  elif grammar_metric > 0.5:
    grammar_score = 6
  elif grammar_metric > 0.3:
    grammar_score = 4
  else:
    grammar_score = 2
  print("GRAMMAR SCORE : ",grammar_score)


  # FOR DISTICT WORDS

  distinct_words = len(set(lower_text))
  distinct_metric = distinct_words / word_count if distinct_words != 0 else 0
  distinct_score = 0
  if distinct_metric >= 0.9:
    distinct_score = 10
  elif distinct_metric >= 0.7:
    distinct_score = 8
  elif distinct_metric >= 0.5:
    distinct_score = 6
  elif distinct_metric >= 0.3:
    distinct_score = 4
  else:
    distinct_score = 2
  if word_count < 7:
    distinct_score = 2

  print("DISTINCT SCORE :",distinct_score)



     # FOR FILLER WORDS

  single_fillers = ["um", "uh", "like", "so", "actually", "basically", "right",
                  "well", "kinda", "okay", "hmm", "ah"]
  multi_fillers = ["you know", "i mean", "sort of", "kind of"]
  joined_text = " ".join(lower_text)
  filler_count = 0

  for w in multi_fillers:
    filler_count += joined_text.count(w)

  for x in single_fillers:
    filler_count += lower_text.count(x)


  filler_metric = (filler_count/word_count)*100
  filler_score = 0
  if filler_metric <= 3:
    filler_score = 15
  elif filler_metric <= 6:
    filler_score = 12
  elif filler_metric <= 9:
    filler_score = 9
  elif filler_metric <= 12:
    filler_score = 6
  else:
    filler_score = 3

  if word_count < 7:
    filler_score = 3

  print("FILLER SCORE :  ",filler_score)

   # FOR SENTIMENT WORDS

  vs = analyzer.polarity_scores(text)
  compound_val = vs['compound']
  compound_score = 0
  if compound_val >=0.9:
    compound_score = 15
  elif compound_val >= 0.7:
    compound_score = 12
  elif compound_val >= 0.5:
    compound_score = 9
  elif compound_val >= 0.3:
    compound_score = 6
  else:
    compound_score = 3

  print("SENTIMENT SCORE:",compound_score)

  TOTAL_SCORE = salulation_score + speech_score + grammar_score + distinct_score + filler_score + compound_score + word_presence_score
  return f'TOTAL_SCORE  :  {TOTAL_SCORE}'

introduction_text = input("PLEASE INTRODUCE ABOUT YOURSELF:  ")
duration = float(input("DURATION OF THE INTRODUCTION IN SECONDS:  "))
rubic_evulation(introduction_text,duration)
