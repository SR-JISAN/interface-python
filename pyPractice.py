

notes = [

  {
      "id": 1,
      "term" : "variable",
      "description" :"A name that store a value",
      "js_equivalent" : "let/const/var" ,
      "tags": ["python", "basics"],
      "learned": True
  } ,
  {
      "id": 2,
      "term" : "list",
      "description" :"A order collections of value",
      "js_equivalent" : "Array" ,
      "tags": ["python", "data"],
      "learned": True
  } ,
  {
      "id": 3,
      "term" : "dict",
      "description" :"key-value pairs, like a javascript object",
      "js_equivalent" : "object" ,
      "tags": ["python", "data"],
      "learned": False
  } ,
  {
      "id": 4,
      "term" : "function",
      "description" :"A reuseable block of code define with def",
      "js_equivalent" : "function" ,
      "tags": ["python", "basics"],
      "learned": False
  } 

]

for note in notes :
    print(note["description"])

query = "LI"

for note in notes : 
    if query.lower() in note["term"].lower() :
        print(f"found :  {note["term"]}")

def find_term (notes, name):
    for note in notes :
        if note["term"] == name :
            return note
print(find_term(notes, "dict"))
print(find_term(notes, "variable"))