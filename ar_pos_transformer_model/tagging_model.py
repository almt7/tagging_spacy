import spacy
import os

# load the trained model
nlp = spacy.load(os.path.join(os.path.dirname(__file__), "model-best"))

sentence_1 = "ذهب الولد إلى المدرسة بالسيارة الجديدة."
sentence_2 = "تجلس الفتاة على الكرسي في الحديقة."
sentence_3 = "يقرأ الطالب الكتاب في المكتبة."
sentence_4 = "يلعب الأطفال في الحديقة بعد المدرسة."

doc = nlp(sentence_1)
for token in doc:
    print(token.text, token.tag_)

doc = nlp(sentence_2)
for token in doc:
    print(token.text, token.tag_)

doc = nlp(sentence_3)
for token in doc:
    print(token.text, token.tag_)

doc = nlp(sentence_4)
for token in doc:
    print(token.text, token.tag_)