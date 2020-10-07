import pyttsx3
import PyPDF2

print("Starting App")
book = open('Python Pygame Tutorial.pdf', 'rb')#Book Name, Don't Remove The 'rb'
pdfReader = PyPDF2.PdfFileReader(book)
pages = pdfReader.numPages
print('Pages: ',pages)
speaker = pyttsx3.init()
for num in range(0, pages):
    page = pdfReader.getPage(num)
    text = page.extractText()
    speaker.say(text)
    speaker.runAndWait()
