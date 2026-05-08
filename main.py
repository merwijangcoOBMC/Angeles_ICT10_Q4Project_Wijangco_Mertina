from pyscript import document

class Classmate:
    def __init__(self, name, section, subject):
        self.name = name
        self.section = section
        self.subject = subject

    def introduce(self):
        return f"{self.name} from {self.section} likes {self.subject}.<br>"

classmates = [
    Classmate("Mishca", "10-E", "Math"),
    Classmate("Tori", "10-R", "Science"),
    Classmate("Jeremy", "10-E", "Math"),
    Classmate("Alexa", "10-E", "English"),
    Classmate("Venice", "10-E", "History")
]

def show(event=None):
    output = ""
    for c in classmates:
        output += c.introduce()
    document.getElementById("output").innerHTML = output

def add(event):
    n = document.getElementById("name").value
    s = document.getElementById("section").value
    sub = document.getElementById("subject").value

    classmates.append(Classmate(n, s, sub))