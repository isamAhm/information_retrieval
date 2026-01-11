
import csv

data = [
    (1, "ከወር በፊት ስራ ለመቀጠር ያስገባሁትን CV ቤት ውስጥ የለውዝ መጠቅለያ ሆኖ አገኘሁት", "Negative"),
    (2, "ሁሌ ግዜ መጠጥ ለቅም አልና ጉብ ማድመቀተው ጉብ ያስከፍለኛል", "Negative"),
    (3, "ለሀበሻ ችግርሽን ስትነግሪው ያዳምጥና ያዳምጥና ይረዳኛል ብለሽ ስትጠብቂ 'እና በረረ ይሄነ ነው'", "Negative"),
    (4, "ፀጉር ቤት ገብተህ እየተቆረጥክ ቆርለህ ፀጉርህ እየሸሸ ነው ሲልህ እና ምን ያስጮህሃል ???", "Negative"),
    (5, "የፋይዳ ፎቶ", "Positive"),
    (6, "አጭር ፍቅር የራበው ቤተሰብህን ልታስተዋውቅ ወሰድካት ማዘርህ የማን ናት ድንቡሽቡሽ ብላ እንዳትስቅባት", "Negative"),
    (7, "የህበሻ ምክር ስትሰማው ተመስገን የኔ ብቻ መስሎኝ ደንግጬ ነበር", "Positive"),
    (8, "ግቢ ላይ ጀለስችህ ጋር ድንገት ስታወራ ስርቅ ልትገባ ስትል እነሱ ገብተው አንተ ሲልንብህ", "Negative"),
    (9, "ማዘር ሸማቾች ዘይት ሲመጣ", "Neutral"),
    (10, "የጥርስ Brace ያደረገች ቺክ እየሽኮሽኮች ወሬ ሲያወሩህ እና አደገኛ አየር ለብለሽ የምታወሪው ምላስሽን እንዳይሰርቅሽ ነው?", "Negative")
]

# Add placeholders for 11-100
for i in range(11, 101):
    data.append((i, f"Meme text placeholder {i}", "Neutral"))

with open('amharic_memes.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Id', 'meme_text', 'sentiment'])
    for row in data:
        writer.writerow(row)
        
print("CSV generated successfully.")
