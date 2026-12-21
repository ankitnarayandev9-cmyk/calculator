marks = {
    "harry": 100,
    "subham": 22,
    "rohan": 34,
    0: "subham"
}

#print(marks.items())
#print(marks.keys())
#print(marks.values())
marks.update({"subham":99 ,  "rohan": 78})
print(marks.get("harry"))
